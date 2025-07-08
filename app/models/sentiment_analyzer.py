"""
Simplified Sentiment Analyzer for Dream Analysis
"""

from collections import Counter
from datetime import datetime, timedelta

class SentimentAnalyzer:
    """Analyzes sentiment and emotional patterns in dreams using keyword-based approach"""
    
    def __init__(self):
        # Emotional intensity keywords
        self.intensity_words = {
            'very': 2.0,
            'extremely': 3.0,
            'really': 1.5,
            'quite': 1.3,
            'slightly': 0.7,
            'barely': 0.5,
            'not': -1.0,
            'never': -2.0,
            'always': 2.0
        }
        
        # Positive and negative keywords
        self.positive_words = {
            'happy', 'joy', 'excited', 'peaceful', 'wonderful', 'amazing', 'beautiful',
            'love', 'loved', 'loving', 'great', 'good', 'nice', 'pleasant', 'delightful',
            'fantastic', 'excellent', 'perfect', 'wonderful', 'magical', 'free', 'freedom',
            'success', 'successful', 'win', 'winning', 'victory', 'triumph', 'achievement'
        }
        
        self.negative_words = {
            'scared', 'terrified', 'fear', 'panic', 'anxiety', 'sad', 'depressed',
            'melancholy', 'grief', 'sorrow', 'angry', 'mad', 'furious', 'rage',
            'irritated', 'confused', 'lost', 'helpless', 'hopeless', 'despair',
            'nightmare', 'horror', 'terrible', 'awful', 'bad', 'evil', 'danger',
            'threat', 'attack', 'chase', 'fall', 'falling', 'death', 'dead'
        }
        
        # Dream-specific emotional indicators
        self.dream_emotions = {
            'positive': ['happy', 'joy', 'excited', 'peaceful', 'wonderful', 'amazing'],
            'negative': ['scared', 'terrified', 'sad', 'angry', 'confused', 'lost'],
            'neutral': ['normal', 'ordinary', 'usual', 'regular', 'standard']
        }
    
    def analyze_sentiment(self, text):
        """Analyze sentiment of dream text using keyword counting"""
        if not text or len(text.strip()) < 5:
            return {
                'score': 0.0,
                'label': 'neutral',
                'confidence': 0.0
            }
        
        text_lower = text.lower()
        words = text_lower.split()
        
        # Count positive and negative words
        positive_count = sum(1 for word in words if word in self.positive_words)
        negative_count = sum(1 for word in words if word in self.negative_words)
        
        # Calculate base polarity
        total_words = len(words)
        if total_words == 0:
            polarity = 0.0
        else:
            polarity = (positive_count - negative_count) / total_words
        
        # Adjust sentiment based on dream-specific keywords
        adjusted_score = self._adjust_sentiment(text_lower, polarity)
        
        # Determine sentiment label
        if adjusted_score > 0.1:
            label = 'positive'
        elif adjusted_score < -0.1:
            label = 'negative'
        else:
            label = 'neutral'
        
        # Calculate confidence based on word count and polarity strength
        confidence = min(abs(adjusted_score) + (len(text) / 1000), 1.0)
        
        return {
            'score': round(adjusted_score, 3),
            'label': label,
            'confidence': round(confidence, 3),
            'subjectivity': round(abs(adjusted_score), 3)
        }
    
    def _adjust_sentiment(self, text, base_polarity):
        """Adjust sentiment score based on dream-specific context"""
        adjustment = 0.0
        
        # Check for intensity modifiers
        for word, intensity in self.intensity_words.items():
            if word in text:
                adjustment += intensity * 0.1
        
        # Check for dream-specific emotional indicators
        positive_count = sum(1 for word in self.dream_emotions['positive'] if word in text)
        negative_count = sum(1 for word in self.dream_emotions['negative'] if word in text)
        
        adjustment += (positive_count - negative_count) * 0.2
        
        # Apply adjustment
        adjusted_score = base_polarity + adjustment
        
        # Clamp to [-1, 1] range
        return max(-1.0, min(1.0, adjusted_score))
    
    def analyze_trends(self, dreams):
        """Analyze sentiment trends over time"""
        if not dreams:
            return {'error': 'No dreams available'}
        
        # Group dreams by week
        weekly_sentiments = {}
        
        for dream in dreams:
            if dream.date and dream.sentiment_score is not None:
                # Get week start date
                week_start = dream.date - timedelta(days=dream.date.weekday())
                week_key = week_start.isoformat()
                
                if week_key not in weekly_sentiments:
                    weekly_sentiments[week_key] = []
                
                weekly_sentiments[week_key].append(dream.sentiment_score)
        
        # Calculate average sentiment per week
        trends = []
        for week, scores in sorted(weekly_sentiments.items()):
            avg_sentiment = sum(scores) / len(scores)
            trends.append({
                'week': week,
                'average_sentiment': round(avg_sentiment, 3),
                'dream_count': len(scores)
            })
        
        # Calculate overall statistics
        all_scores = [dream.sentiment_score for dream in dreams if dream.sentiment_score is not None]
        
        if all_scores:
            avg_sentiment = sum(all_scores) / len(all_scores)
            sentiment_std = (sum((s - avg_sentiment) ** 2 for s in all_scores) / len(all_scores)) ** 0.5
        else:
            avg_sentiment = 0
            sentiment_std = 0
        
        return {
            'weekly_trends': trends,
            'overall_stats': {
                'average_sentiment': round(avg_sentiment, 3),
                'sentiment_std': round(sentiment_std, 3),
                'total_dreams': len(all_scores),
                'positive_dreams': len([s for s in all_scores if s > 0.1]),
                'negative_dreams': len([s for s in all_scores if s < -0.1]),
                'neutral_dreams': len([s for s in all_scores if -0.1 <= s <= 0.1])
            }
        }
    
    def get_emotional_patterns(self, dreams):
        """Identify emotional patterns in dreams"""
        emotion_counts = Counter()
        sentiment_ranges = {
            'very_negative': 0,
            'negative': 0,
            'neutral': 0,
            'positive': 0,
            'very_positive': 0
        }
        
        for dream in dreams:
            if dream.sentiment_score is not None:
                # Count sentiment ranges
                if dream.sentiment_score < -0.5:
                    sentiment_ranges['very_negative'] += 1
                elif dream.sentiment_score < -0.1:
                    sentiment_ranges['negative'] += 1
                elif dream.sentiment_score < 0.1:
                    sentiment_ranges['neutral'] += 1
                elif dream.sentiment_score < 0.5:
                    sentiment_ranges['positive'] += 1
                else:
                    sentiment_ranges['very_positive'] += 1
                
                # Count emotion labels
                if dream.sentiment_label:
                    emotion_counts[dream.sentiment_label] += 1
        
        return {
            'emotion_distribution': dict(emotion_counts),
            'sentiment_ranges': sentiment_ranges,
            'total_analyzed': len([d for d in dreams if d.sentiment_score is not None])
        } 