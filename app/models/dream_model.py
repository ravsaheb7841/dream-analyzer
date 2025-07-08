"""
Dream Database Model
"""

from app import db
from datetime import datetime
import json
from app.models.user import User

class Dream(db.Model):
    """Dream entry model"""
    __tablename__ = 'dreams'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    date = db.Column(db.Date, nullable=False, default=datetime.utcnow)
    mood = db.Column(db.String(50), default='neutral')
    sleep_quality = db.Column(db.Integer, default=5)  # 1-10 scale
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    
    # Analysis results
    themes = db.Column(db.Text)  # JSON string of themes
    emotions = db.Column(db.Text)  # JSON string of emotions
    sentiment_score = db.Column(db.Float, default=0.0)
    sentiment_label = db.Column(db.String(50), default='neutral')
    
    # Metadata
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    image_path = db.Column(db.String(300), nullable=True)
    
    def __repr__(self):
        return f'<Dream {self.title}>'
    
    def to_dict(self):
        """Convert dream to dictionary"""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'date': self.date.isoformat() if self.date else None,
            'mood': self.mood,
            'sleep_quality': self.sleep_quality,
            'themes': json.loads(self.themes) if self.themes else [],
            'emotions': json.loads(self.emotions) if self.emotions else [],
            'sentiment_score': self.sentiment_score,
            'sentiment_label': self.sentiment_label,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'image_path': self.image_path
        }
    
    @property
    def themes_list(self):
        """Get themes as list"""
        return json.loads(self.themes) if self.themes else []
    
    @property
    def emotions_list(self):
        """Get emotions as list"""
        return json.loads(self.emotions) if self.emotions else [] 