from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime

db = SQLAlchemy()

class User(db.Model, UserMixin):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    tracked_media = db.relationship('UserMedia', backref='user', lazy=True, cascade="all, delete-orphan")
    comments = db.relationship('Comment', backref='user', lazy=True, cascade="all, delete-orphan")

class Media(db.Model):
    __tablename__ = 'media'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    type = db.Column(db.String(20), nullable=False) # 'movie', 'series', 'book'
    genre = db.Column(db.String(50), nullable=False) # 'Bilim Kurgu', 'Aksiyon', 'Roman', 'Belgesel', 'Dram', etc.
    creator = db.Column(db.String(100)) # Director or Author
    description = db.Column(db.Text)
    cover_image = db.Column(db.String(500)) # Poster URL or local path
    release_year = db.Column(db.Integer)
    total_pages_or_duration = db.Column(db.Integer) # Total minutes for videos, pages for books

    # Relationships
    users_tracking = db.relationship('UserMedia', backref='media', lazy=True, cascade="all, delete-orphan")
    comments = db.relationship('Comment', backref='media', lazy=True, cascade="all, delete-orphan")

class UserMedia(db.Model):
    __tablename__ = 'user_media'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    media_id = db.Column(db.Integer, db.ForeignKey('media.id'), nullable=False)
    status = db.Column(db.String(30), default='wishlist') # 'wishlist', 'watching_reading', 'completed', 'abandoned'
    progress = db.Column(db.Integer, default=0) # current page or current minute
    rating = db.Column(db.Integer, default=0) # User's personal rating (1-10)
    review = db.Column(db.Text) # User's personal review
    abandon_reason = db.Column(db.Text) # Note for abandoned content
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Constraint to prevent duplicate tracking
    __table_args__ = (db.UniqueConstraint('user_id', 'media_id', name='_user_media_uc'),)

class Comment(db.Model):
    __tablename__ = 'comments'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    media_id = db.Column(db.Integer, db.ForeignKey('media.id'), nullable=False)
    content = db.Column(db.Text, nullable=False)
    rating = db.Column(db.Integer, nullable=True) # Rating associated with comment (1-10)
    ai_summary = db.Column(db.Text) # One-sentence AI summary
    is_spoiler = db.Column(db.Boolean, default=False) # Marked by AI or user
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
