# 🍿 Popcorn & Pages - Medya ve Kültür Takip Ajandası

Popcorn & Pages; izlediğiniz filmleri, kaldığınız dizi dakikalarını ve okuduğunuz kitapların sayfa numaralarını tek bir noktadan yönetmenizi sağlayan, premium arayüz tasarımına ve Gemini AI entegrasyonuna sahip kişisel bir kültür takip ajandasıdır.

---

## 🚀 Öne Çıkan Özellikler

*   **📊 Dinamik Profil & İstatistik Paneli**: Aylık tüketim miktarlarınızı, favori türlerinizi (🚀 Bilim Kurgu, 💥 Aksiyon vb.) ve kitaplarda bitirdiğiniz toplam sayfa sayılarını görsel grafik kartlarıyla takip edin.
*   **📋 Kanban Durum Yönetimi**: İçerikleri *İstek Listesi*, *Şu An Takipte*, *Tamamlandı* veya *Bırakıldı* sütunlarına taşıyın. Kaldığınız dakika/sayfa bilgisini veritabanına anlık kaydedin.
*   **🔍 Gelişmiş Arama & Filtreleme**: Tüm içerikleri türüne, çıkış yılına veya formatına (Film, Dizi, Kitap) göre saniyeler içinde filtreleyin.
*   **🤖 Gemini AI "Moduma Göre Öner" Asistanı**: O anki ruh halinizi samimi bir şekilde yazın; Gemini, kütüphaneden sizin için en uygun 3 eseri nedenleriyle birlikte listelesin.
*   **🛡️ Spoiler Moderasyonu & AI Özet**: Yazılan uzun eleştirileri tek cümlede özetleyen ve spoiler (sürprizbozan) içeren yorumları otomatik olarak perdeleyen akıllı moderatör servisi.
*   **🎨 Premium Koyu Tema**: Netflix ve Letterboxd esintili, göz yormayan derin mor/siyah cam efekti (Glassmorphism) arayüzü ve akıcı hover animasyonları.

---

## 🛠️ Teknoloji Yığını

*   **Backend**: Python, Flask, Flask-SQLAlchemy (SQLite), Flask-Login
*   **AI Service**: Google Gemini API (`gemini-1.5-flash`)
*   **Frontend**: HTML5, Vanilla CSS3 (Glassmorphism), Javascript (ES6), Bootstrap 5 (Dark Mode)

---

## 📦 Kurulum ve Çalıştırma

### 1. Projeyi Klonlayın
```bash
git clone https://github.com/kullanici-adiniz/kultur-takip.git
cd kultur-takip
```

### 2. Bağımlılıkları Yükleyin
```bash
pip install -r requirements.txt
```

### 3. Çevre Değişkenlerini Ayarlayın
Klasör içinde bulunan `.env` dosyasını açarak kendi Gemini API anahtarınızı tanımlayın:
```env
SECRET_KEY=kultur_takip_secret_key_12345
GEMINI_API_KEY=KENDI_GEMINI_API_ANAHTARINIZ
```

### 4. Uygulamayı Başlatın
```bash
python app.py
```
Uygulama çalıştırıldığında veritabanı otomatik olarak oluşturulacak ve seed verileri (12 adet klasik eser) yüklenecektir. Tarayıcınızdan `http://127.0.0.1:5000` adresine giderek kullanmaya başlayabilirsiniz.
