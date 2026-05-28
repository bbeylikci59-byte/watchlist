import os
import json
import logging
from datetime import datetime, timedelta
from flask import Flask, render_template, redirect, url_for, request, flash, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'kultur_takip_secret_key_12345')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///kultur_takip.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize DB
from models import db, User, Media, UserMedia, Comment
db.init_app(app)

# Initialize Login Manager
login_manager = LoginManager()
login_manager.login_view = 'login'
login_manager.login_message = 'Bu sayfaya erişebilmek için lütfen giriş yapın.'
login_manager.login_message_category = 'warning'
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Initialize Gemini API safely
gemini_configured = False
api_key = os.getenv("GEMINI_API_KEY")
if api_key and api_key != "YOUR_GEMINI_API_KEY_HERE":
    try:
        genai.configure(api_key=api_key)
        # Test connection or model initialization
        model = genai.GenerativeModel('gemini-1.5-flash')
        gemini_configured = True
        logger.info("Gemini API configured successfully.")
    except Exception as e:
        logger.error(f"Gemini API initialization failed: {e}")
else:
    logger.warning("Gemini API Key is not set or placeholder is used. Running in fallback mode.")

# Create DB Tables
with app.app_context():
    db.create_all()

# --- AI Helper Functions ---

def analyze_comment_ai(comment_text, media_title):
    """
    Scans the comment using Gemini for spoilers and creates a 1-sentence Turkish summary.
    If Gemini is not configured, uses simple fallback logic.
    """
    default_summary = comment_text[:60] + "..." if len(comment_text) > 60 else comment_text
    default_spoiler = False
    
    # Simple local heuristic for fallback
    spoiler_keywords = ["sonunda", "ölüyor", "katil", "meğer", "şaşırtıcı", "finalde", "bitiş", "öldü"]
    if any(word in comment_text.lower() for word in spoiler_keywords):
        default_spoiler = True

    if not gemini_configured:
        return default_spoiler, default_summary

    prompt = f"""
    Sen gelişmiş bir medya moderatör yapay zekasısın.
    Aşağıda '{media_title}' isimli eser için yazılmış bir kullanıcı yorumu bulunmaktadır.
    İki işlem yapmanı istiyoruz:
    1. Bu yorum kritik sürprizbozan (spoiler) / filmin-kitabın sonuna veya önemli olay örgüleri detaylarına dair ifşa içeriyor mu? (Evet ise true, Hayır ise false)
    2. Bu uzun yorumu tam olarak TEK bir kısa Türkçe cümle ile özetle. Özet nesnel ve yorumun ana fikrini yansıtmalıdır.
    
    Yorum: "{comment_text}"
    
    Yanıtı sadece ve sadece aşağıdaki geçerli JSON formatında döndür, başka hiçbir şey yazma:
    {{
        "is_spoiler": true veya false,
        "summary": "Tek cümlelik özet buraya gelecek."
    }}
    """
    
    try:
        model = genai.GenerativeModel('gemini-1.5-flash', generation_config={"response_mime_type": "application/json"})
        response = model.generate_content(prompt)
        result = json.loads(response.text.strip())
        
        is_spoiler = result.get("is_spoiler", default_spoiler)
        summary = result.get("summary", default_summary)
        return is_spoiler, summary
    except Exception as e:
        logger.error(f"AI analysis failed, fallback used: {e}")
        return default_spoiler, default_summary


def recommend_media_ai(mood_text, available_media_list):
    """
    Uses Gemini to select the top 3 items matching user's mood.
    Returns list of {"media_id": X, "reason": "Y"}
    """
    # Fallback to 3 items from database if Gemini fails
    fallback_recommendations = []
    for i, item in enumerate(available_media_list[:3]):
        fallback_recommendations.append({
            "media_id": item["id"],
            "reason": f"Ruh halinize hitap edebilecek popüler bir {item['type']} tercihi."
        })

    if not gemini_configured:
        return fallback_recommendations

    # Prepare available media catalog for context
    catalog_str = json.dumps(available_media_list, ensure_ascii=False)
    
    prompt = f"""
    Sen kişisel bir medya ve kültür danışmanı yapay zekasısın.
    Kullanıcının o anki ruh hali (mood): "{mood_text}"
    
    Veritabanımızda bulunan içerikler (Katalog):
    {catalog_str}
    
    Bu katalog içinden, kullanıcının ruh haline EN UYGUN TAM 3 içeriği seç. Seçimleri yaparken tür, format ve açıklama uyumuna dikkat et. Her bir seçim için neden bu içeriği önerdiğini açıklayan kısa ve samimi 1-2 cümlelik Türkçe bir öneri nedeni yaz.
    
    Yanıtı sadece ve sadece aşağıdaki geçerli JSON formatında döndür, başka hiçbir metin veya açıklama ekleme:
    [
        {{"media_id": 1, "reason": "Neden önerildiğine dair açıklama..."}},
        {{"media_id": 2, "reason": "Neden önerildiğine dair açıklama..."}},
        {{"media_id": 3, "reason": "Neden önerildiğine dair açıklama..."}}
    ]
    """
    
    try:
        model = genai.GenerativeModel('gemini-1.5-flash', generation_config={"response_mime_type": "application/json"})
        response = model.generate_content(prompt)
        recommendations = json.loads(response.text.strip())
        if isinstance(recommendations, list) and len(recommendations) > 0:
            return recommendations[:3]
        return fallback_recommendations
    except Exception as e:
        logger.error(f"AI recommendation failed, fallback used: {e}")
        return fallback_recommendations


# --- Routes ---

@app.route('/')
def index():
    query = request.args.get('q', '')
    genre_filter = request.args.get('genre', '')
    type_filter = request.args.get('type', '')
    
    # Query database
    media_query = Media.query
    
    if query:
        media_query = media_query.filter(Media.title.ilike(f'%{query}%') | Media.creator.ilike(f'%{query}%'))
    if genre_filter:
        media_query = media_query.filter_by(genre=genre_filter)
    if type_filter:
        media_query = media_query.filter_by(type=type_filter)
        
    media_items = media_query.all()
    
    # Get distinct genres for the filter dropdown
    genres = db.session.query(Media.genre).distinct().all()
    genres = [g[0] for g in genres]
    
    return render_template('index.html', media_items=media_items, genres=genres, active_genre=genre_filter, active_type=type_filter, query=query)


@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
        
    if request.method == 'POST':
        username = request.form.get('username').strip()
        password = request.form.get('password')
        
        if not username or not password:
            flash('Lütfen tüm alanları doldurun.', 'danger')
            return redirect(url_for('register'))
            
        existing_user = User.query.filter_by(username=username).first()
        if existing_user:
            flash('Bu kullanıcı adı zaten alınmış.', 'danger')
            return redirect(url_for('register'))
            
        hashed_password = generate_password_hash(password, method='pbkdf2:sha256')
        new_user = User(username=username, password_hash=hashed_password)
        db.session.add(new_user)
        db.session.commit()
        
        login_user(new_user)
        flash('Kaydınız başarıyla tamamlandı!', 'success')
        return redirect(url_for('index'))
        
    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
        
    if request.method == 'POST':
        username = request.form.get('username').strip()
        password = request.form.get('password')
        
        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            flash('Giriş başarılı. Tekrar hoş geldiniz!', 'success')
            return redirect(url_for('index'))
        else:
            flash('Geçersiz kullanıcı adı veya şifre.', 'danger')
            
    return render_template('login.html')


@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Başarıyla çıkış yapıldı.', 'info')
    return redirect(url_for('index'))


@app.route('/media/<int:media_id>', methods=['GET'])
def media_detail(media_id):
    media = Media.query.get_or_404(media_id)
    
    # Get public comments
    comments = Comment.query.filter_by(media_id=media_id).order_by(Comment.created_at.desc()).all()
    
    # Get current user's tracking info
    user_media = None
    if current_user.is_authenticated:
        user_media = UserMedia.query.filter_by(user_id=current_user.id, media_id=media_id).first()
        
    return render_template('media_detail.html', media=media, comments=comments, user_media=user_media)


@app.route('/media/<int:media_id>/track', methods=['POST'])
@login_required
def track_media(media_id):
    media = Media.query.get_or_404(media_id)
    status = request.form.get('status')
    
    # Gather optional tracking data
    progress = request.form.get('progress', 0)
    rating = request.form.get('rating', 0)
    review = request.form.get('review', '').strip()
    abandon_reason = request.form.get('abandon_reason', '').strip()
    
    try:
        progress = int(progress) if progress else 0
    except ValueError:
        progress = 0
        
    try:
        rating = int(rating) if rating else 0
    except ValueError:
        rating = 0
        
    # Check if there is already a tracking record
    user_media = UserMedia.query.filter_by(user_id=current_user.id, media_id=media_id).first()
    
    if not user_media:
        user_media = UserMedia(user_id=current_user.id, media_id=media_id)
        db.session.add(user_media)
        
    user_media.status = status
    user_media.progress = progress
    user_media.rating = rating
    user_media.review = review
    user_media.abandon_reason = abandon_reason
    user_media.updated_at = datetime.utcnow()
    
    # Handle public comments if review is submitted (completed state)
    if status == 'completed' and review:
        # Check if user already commented on this
        existing_comment = Comment.query.filter_by(user_id=current_user.id, media_id=media_id).first()
        
        # Analyze comment with Gemini AI
        is_spoiler, ai_summary = analyze_comment_ai(review, media.title)
        
        if existing_comment:
            existing_comment.content = review
            existing_comment.rating = rating
            existing_comment.is_spoiler = is_spoiler
            existing_comment.ai_summary = ai_summary
        else:
            new_comment = Comment(
                user_id=current_user.id,
                media_id=media_id,
                content=review,
                rating=rating,
                is_spoiler=is_spoiler,
                ai_summary=ai_summary
            )
            db.session.add(new_comment)
            
    db.session.commit()
    flash('İçerik durumunuz başarıyla güncellendi.', 'success')
    return redirect(url_for('media_detail', media_id=media_id))


@app.route('/profile')
@login_required
def profile_redirect():
    return redirect(url_for('profile', username=current_user.username))


@app.route('/profile/<username>')
@login_required
def profile(username):
    user = User.query.filter_by(username=username).first_or_404()
    
    # Fetch all tracked items
    tracked = UserMedia.query.filter_by(user_id=user.id).all()
    
    # Kanban structures
    wishlist = [t for t in tracked if t.status == 'wishlist']
    watching_reading = [t for t in tracked if t.status == 'watching_reading']
    completed = [t for t in tracked if t.status == 'completed']
    abandoned = [t for t in tracked if t.status == 'abandoned']
    
    # Calculate stats
    now = datetime.utcnow()
    start_of_month = datetime(now.year, now.month, 1)
    
    # "Bu ay X film/dizi izledin, Y kitap bitirdin."
    monthly_completed = UserMedia.query.filter(
        UserMedia.user_id == user.id,
        UserMedia.status == 'completed',
        UserMedia.updated_at >= start_of_month
    ).all()
    
    monthly_movies_series = len([c for c in monthly_completed if c.media.type in ['movie', 'series']])
    monthly_books = len([c for c in monthly_completed if c.media.type == 'book'])
    
    # "Favori türün: Z"
    favorite_genre = "Henüz yok 🍿"
    completed_items = [t for t in tracked if t.status == 'completed']
    if completed_items:
        genres = [item.media.genre for item in completed_items if item.media.genre]
        if genres:
            favorite_genre = max(set(genres), key=genres.count)
            # Add emoji depending on genre
            genre_emojis = {
                'Bilim Kurgu': '🚀 Bilim Kurgu',
                'Aksiyon': '💥 Aksiyon',
                'Roman': '📚 Roman',
                'Belgesel': '🌍 Belgesel',
                'Dram': '🎭 Dram',
                'Gizem': '🔍 Gizem',
                'Tarih': '🏛️ Tarih',
                'Fantastik': '🪄 Fantastik'
            }
            favorite_genre = genre_emojis.get(favorite_genre, favorite_genre)
            
    # "Kitaplarda toplam W sayfa devirdin."
    # Sum progress for active books + total pages of completed books
    total_pages = 0
    for t in tracked:
        if t.media.type == 'book':
            if t.status == 'completed':
                total_pages += t.media.total_pages_or_duration
            elif t.status == 'watching_reading':
                total_pages += t.progress

    return render_template(
        'profile.html', 
        user=user, 
        wishlist=wishlist, 
        watching_reading=watching_reading,
        completed=completed,
        abandoned=abandoned,
        monthly_movies_series=monthly_movies_series,
        monthly_books=monthly_books,
        favorite_genre=favorite_genre,
        total_pages=total_pages
    )


# --- AI Chat Recommendation Endpoint (AJAX) ---

@app.route('/ai/recommend', methods=['POST'])
@login_required
def ai_recommend():
    data = request.get_json() or {}
    mood = data.get('mood', '').strip()
    
    if not mood:
        return jsonify({"error": "Lütfen ruh halinizi yazın."}), 400
        
    # Get all catalog items to feed into AI
    media_items = Media.query.all()
    available_list = []
    for item in media_items:
        available_list.append({
            "id": item.id,
            "title": item.title,
            "type": "Kitap" if item.type == "book" else ("Film" if item.type == "movie" else "Dizi"),
            "genre": item.genre,
            "creator": item.creator,
            "description": item.description
        })
        
    # Call Gemini recommendation helper
    recommendations = recommend_media_ai(mood, available_list)
    
    # Hydrate recommendations with database records
    result = []
    for rec in recommendations:
        media_id = rec.get("media_id")
        reason = rec.get("reason", "")
        
        media_item = Media.query.get(media_id)
        if media_item:
            result.append({
                "id": media_item.id,
                "title": media_item.title,
                "type": media_item.type,
                "genre": media_item.genre,
                "creator": media_item.creator,
                "cover_image": media_item.cover_image,
                "release_year": media_item.release_year,
                "reason": reason
            })
            
    return jsonify({"recommendations": result})


# --- Error Handlers ---

@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404


if __name__ == '__main__':
    # Dynamically trigger seeding if database is empty on start
    with app.app_context():
        import seed_data
        seed_data.seed_database()
        
    app.run(debug=True, port=5000)

