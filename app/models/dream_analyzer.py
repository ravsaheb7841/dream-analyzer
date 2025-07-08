"""
Dream Analyzer - Simplified NLP-based dream analysis
"""

import re
from collections import Counter
import json

class DreamAnalyzer:
    """Analyzes dream content using simplified NLP techniques"""
    
    def __init__(self):
        # Dream-specific themes and symbols
        self.dream_themes = {
            'flying': ['fly', 'flying', 'float', 'soar', 'wing', 'bird'],
            'falling': ['fall', 'falling', 'drop', 'plunge', 'descend'],
            'chase': ['chase', 'running', 'escape', 'pursue', 'follow'],
            'water': ['water', 'ocean', 'sea', 'river', 'swim', 'drown'],
            'house': ['house', 'home', 'room', 'building', 'door'],
            'family': ['family', 'mother', 'father', 'sister', 'brother', 'parent'],
            'work': ['work', 'office', 'job', 'boss', 'colleague', 'meeting'],
            'school': ['school', 'class', 'teacher', 'student', 'exam', 'homework'],
            'death': ['death', 'die', 'dead', 'funeral', 'grave'],
            'marriage': ['marriage', 'wedding', 'bride', 'groom', 'ceremony'],
            'pregnancy': ['pregnant', 'baby', 'birth', 'pregnancy'],
            'naked': ['naked', 'nude', 'clothes', 'undress'],
            'teeth': ['teeth', 'tooth', 'dental', 'mouth'],
            'car': ['car', 'drive', 'vehicle', 'road', 'travel'],
            'animals': ['animal', 'dog', 'cat', 'bird', 'snake', 'spider']
        }
        
        self.emotion_keywords = {
            'fear': ['afraid', 'scared', 'terrified', 'fear', 'panic', 'anxiety'],
            'joy': ['happy', 'joy', 'excited', 'elated', 'pleased', 'delighted'],
            'sadness': ['sad', 'depressed', 'melancholy', 'grief', 'sorrow'],
            'anger': ['angry', 'mad', 'furious', 'rage', 'irritated'],
            'surprise': ['surprised', 'shocked', 'amazed', 'astonished'],
            'disgust': ['disgusted', 'revolted', 'sickened', 'nauseated'],
            'love': ['love', 'affection', 'romance', 'passion', 'tenderness'],
            'confusion': ['confused', 'puzzled', 'bewildered', 'perplexed']
        }
        
        # Basic stop words
        self.stop_words = {
            'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
            'of', 'with', 'by', 'is', 'are', 'was', 'were', 'be', 'been', 'being',
            'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could',
            'should', 'may', 'might', 'can', 'this', 'that', 'these', 'those',
            'i', 'you', 'he', 'she', 'it', 'we', 'they', 'me', 'him', 'her',
            'us', 'them', 'my', 'your', 'his', 'her', 'its', 'our', 'their'
        }
    
    def preprocess_text(self, text):
        """Clean and preprocess dream text"""
        # Convert to lowercase
        text = text.lower()
        
        # Remove special characters but keep spaces
        text = re.sub(r'[^a-zA-Z\s]', ' ', text)
        
        # Split into words
        words = text.split()
        
        # Remove stop words and short words
        words = [word for word in words if word not in self.stop_words and len(word) > 2]
        
        return words
    
    def extract_themes(self, text):
        """Extract dream themes from text"""
        words = self.preprocess_text(text)
        text_lower = text.lower()
        
        themes = []
        theme_scores = {}
        
        for theme, keywords in self.dream_themes.items():
            score = 0
            for keyword in keywords:
                if keyword in text_lower:
                    score += text_lower.count(keyword)
            
            if score > 0:
                theme_scores[theme] = score
        
        # Sort themes by score and return top themes
        sorted_themes = sorted(theme_scores.items(), key=lambda x: x[1], reverse=True)
        themes = [theme for theme, score in sorted_themes[:5]]
        
        return themes
    
    def extract_emotions(self, text):
        """Extract emotions from dream text"""
        text_lower = text.lower()
        emotions = []
        emotion_scores = {}
        
        for emotion, keywords in self.emotion_keywords.items():
            score = 0
            for keyword in keywords:
                if keyword in text_lower:
                    score += text_lower.count(keyword)
            
            if score > 0:
                emotion_scores[emotion] = score
        
        # Sort emotions by score and return top emotions
        sorted_emotions = sorted(emotion_scores.items(), key=lambda x: x[1], reverse=True)
        emotions = [emotion for emotion, score in sorted_emotions[:3]]
        
        return emotions
    
    def analyze_dream(self, dream_text):
        """Complete dream analysis"""
        if not dream_text or len(dream_text.strip()) < 10:
            return {
                'themes': [],
                'emotions': [],
                'word_count': 0,
                'complexity_score': 0
            }
        
        themes = self.extract_themes(dream_text)
        emotions = self.extract_emotions(dream_text)
        
        # Calculate complexity score
        sentences = dream_text.split('.')
        words = dream_text.split()
        complexity_score = len(sentences) * len(words) / max(len(sentences), 1)
        
        return {
            'themes': themes,
            'emotions': emotions,
            'word_count': len(words),
            'complexity_score': round(complexity_score, 2)
        }
    
    def analyze_themes(self, dreams):
        """Analyze themes across multiple dreams"""
        all_themes = []
        theme_frequency = Counter()
        
        for dream in dreams:
            if dream.description:
                themes = self.extract_themes(dream.description)
                all_themes.extend(themes)
                theme_frequency.update(themes)
        
        # Get most common themes
        common_themes = theme_frequency.most_common(10)
        
        return {
            'theme_frequency': dict(common_themes),
            'total_dreams': len(dreams),
            'unique_themes': len(set(all_themes))
        } 