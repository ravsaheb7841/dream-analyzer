"""
Simplified Pattern Detector for Dream Analysis
"""

from collections import Counter, defaultdict
from datetime import datetime, timedelta
import json
import math

class PatternDetector:
    """Detects patterns and correlations in dream data using simplified algorithms"""
    
    def __init__(self):
        self.pattern_types = {
            'temporal': 'Time-based patterns',
            'thematic': 'Recurring themes',
            'emotional': 'Emotional patterns',
            'correlational': 'Correlations between factors'
        }
    
    def detect_patterns(self, dreams):
        """Main pattern detection method"""
        if not dreams:
            return {'error': 'No dreams available for analysis'}
        
        patterns = {
            'temporal_patterns': self._detect_temporal_patterns(dreams),
            'thematic_patterns': self._detect_thematic_patterns(dreams),
            'emotional_patterns': self._detect_emotional_patterns(dreams),
            'correlational_patterns': self._detect_correlations(dreams),
            'summary': self._generate_pattern_summary(dreams)
        }
        
        return patterns
    
    def _detect_temporal_patterns(self, dreams):
        """Detect time-based patterns"""
        if not dreams:
            return {}
        
        # Group dreams by day of week
        day_of_week_counts = Counter()
        monthly_counts = Counter()
        
        for dream in dreams:
            if dream.date:
                # Day of week pattern
                day_name = dream.date.strftime('%A')
                day_of_week_counts[day_name] += 1
                
                # Month pattern
                month_name = dream.date.strftime('%B')
                monthly_counts[month_name] += 1
        
        # Find most common days and months
        most_common_day = day_of_week_counts.most_common(1)[0] if day_of_week_counts else None
        most_common_month = monthly_counts.most_common(1)[0] if monthly_counts else None
        
        # Convert tuples to dictionaries for JSON serialization
        most_common_day_dict = {'day': most_common_day[0], 'count': most_common_day[1]} if most_common_day else None
        most_common_month_dict = {'month': most_common_month[0], 'count': most_common_month[1]} if most_common_month else None
        
        return {
            'day_of_week_distribution': dict(day_of_week_counts),
            'monthly_distribution': dict(monthly_counts),
            'most_common_day': most_common_day_dict,
            'most_common_month': most_common_month_dict,
            'total_dreams': len(dreams)
        }
    
    def _detect_thematic_patterns(self, dreams):
        """Detect recurring themes and symbols"""
        all_themes = []
        theme_combinations = []
        
        for dream in dreams:
            if dream.themes:
                themes = dream.themes_list
                all_themes.extend(themes)
                
                # Track theme combinations
                if len(themes) >= 2:
                    theme_combinations.append(tuple(sorted(themes)))
        
        # Count theme frequencies
        theme_frequency = Counter(all_themes)
        combination_frequency = Counter(theme_combinations)
        
        # Find recurring themes
        recurring_themes = [theme for theme, count in theme_frequency.items() if count > 1]
        
        # Convert tuple keys to strings for JSON serialization
        theme_combinations_dict = {}
        for combo_tuple, count in combination_frequency.items():
            combo_key = " + ".join(combo_tuple)  # Convert tuple to string
            theme_combinations_dict[combo_key] = count
        
        return {
            'theme_frequency': dict(theme_frequency),
            'recurring_themes': recurring_themes,
            'theme_combinations': theme_combinations_dict,
            'most_common_themes': [{'theme': theme, 'count': count} for theme, count in theme_frequency.most_common(5)],
            'unique_themes': len(set(all_themes))
        }
    
    def _detect_emotional_patterns(self, dreams):
        """Detect emotional patterns and trends"""
        emotions = []
        sentiment_scores = []
        mood_counts = Counter()
        
        for dream in dreams:
            if dream.emotions:
                emotions.extend(dream.emotions_list)
            
            if dream.sentiment_score is not None:
                sentiment_scores.append(dream.sentiment_score)
            
            if dream.mood:
                mood_counts[dream.mood] += 1
        
        # Analyze sentiment trends
        sentiment_stats = {}
        if sentiment_scores:
            mean_sentiment = sum(sentiment_scores) / len(sentiment_scores)
            variance = sum((s - mean_sentiment) ** 2 for s in sentiment_scores) / len(sentiment_scores)
            std_sentiment = math.sqrt(variance)
            
            sentiment_stats = {
                'mean': round(mean_sentiment, 3),
                'std': round(std_sentiment, 3),
                'min': round(min(sentiment_scores), 3),
                'max': round(max(sentiment_scores), 3),
                'range': round(max(sentiment_scores) - min(sentiment_scores), 3)
            }
        
        # Count emotions
        emotion_frequency = Counter(emotions)
        
        return {
            'emotion_frequency': dict(emotion_frequency),
            'mood_distribution': dict(mood_counts),
            'sentiment_statistics': sentiment_stats,
            'most_common_emotions': [{'emotion': emotion, 'count': count} for emotion, count in emotion_frequency.most_common(5)],
            'total_emotions_analyzed': len(emotions)
        }
    
    def _detect_correlations(self, dreams):
        """Detect correlations between different factors using simplified correlation"""
        correlations = {}
        
        # Correlation between sleep quality and sentiment
        sleep_sentiment_data = [
            (dream.sleep_quality, dream.sentiment_score)
            for dream in dreams
            if dream.sleep_quality and dream.sentiment_score is not None
        ]
        
        if len(sleep_sentiment_data) > 1:
            correlation = self._calculate_correlation(sleep_sentiment_data)
            correlations['sleep_quality_sentiment'] = round(correlation, 3)
        
        # Correlation between dream length and complexity
        length_complexity_data = [
            (len(dream.description), dream.sentiment_score)
            for dream in dreams
            if dream.description and dream.sentiment_score is not None
        ]
        
        if len(length_complexity_data) > 1:
            correlation = self._calculate_correlation(length_complexity_data)
            correlations['length_sentiment'] = round(correlation, 3)
        
        # Theme-emotion correlations
        theme_emotion_correlations = self._analyze_theme_emotion_correlations(dreams)
        correlations['theme_emotion'] = theme_emotion_correlations
        
        return correlations
    
    def _calculate_correlation(self, data):
        """Calculate Pearson correlation coefficient"""
        if len(data) < 2:
            return 0.0
        
        x_values, y_values = zip(*data)
        
        # Calculate means
        x_mean = sum(x_values) / len(x_values)
        y_mean = sum(y_values) / len(y_values)
        
        # Calculate correlation
        numerator = sum((x - x_mean) * (y - y_mean) for x, y in data)
        x_variance = sum((x - x_mean) ** 2 for x in x_values)
        y_variance = sum((y - y_mean) ** 2 for y in y_values)
        
        if x_variance == 0 or y_variance == 0:
            return 0.0
        
        denominator = math.sqrt(x_variance * y_variance)
        return numerator / denominator if denominator != 0 else 0.0
    
    def _analyze_theme_emotion_correlations(self, dreams):
        """Analyze correlations between themes and emotions"""
        theme_emotion_pairs = defaultdict(list)
        
        for dream in dreams:
            if dream.themes and dream.emotions:
                themes = dream.themes_list
                emotions = dream.emotions_list
                
                for theme in themes:
                    for emotion in emotions:
                        theme_emotion_pairs[f"{theme}_{emotion}"].append(dream.sentiment_score)
        
        # Calculate average sentiment for each theme-emotion pair
        correlations = {}
        for pair, sentiments in theme_emotion_pairs.items():
            if len(sentiments) > 1:
                avg_sentiment = sum(sentiments) / len(sentiments)
                correlations[pair] = round(avg_sentiment, 3)
        
        return correlations
    
    def _generate_pattern_summary(self, dreams):
        """Generate a summary of all detected patterns"""
        total_dreams = len(dreams)
        
        # Calculate basic statistics
        sentiment_scores = [d.sentiment_score for d in dreams if d.sentiment_score is not None]
        sleep_qualities = [d.sleep_quality for d in dreams if d.sleep_quality]
        
        avg_sentiment = sum(sentiment_scores) / len(sentiment_scores) if sentiment_scores else 0
        avg_sleep_quality = sum(sleep_qualities) / len(sleep_qualities) if sleep_qualities else 0
        
        # Find most common patterns
        all_themes = []
        all_emotions = []
        
        for dream in dreams:
            if dream.themes:
                all_themes.extend(dream.themes_list)
            if dream.emotions:
                all_emotions.extend(dream.emotions_list)
        
        most_common_theme = Counter(all_themes).most_common(1)[0] if all_themes else None
        most_common_emotion = Counter(all_emotions).most_common(1)[0] if all_emotions else None
        
        # Convert tuples to dictionaries for JSON serialization
        most_common_theme_dict = {'theme': most_common_theme[0], 'count': most_common_theme[1]} if most_common_theme else None
        most_common_emotion_dict = {'emotion': most_common_emotion[0], 'count': most_common_emotion[1]} if most_common_emotion else None
        
        return {
            'total_dreams_analyzed': total_dreams,
            'average_sentiment': round(avg_sentiment, 3) if not math.isnan(avg_sentiment) else 0,
            'average_sleep_quality': round(avg_sleep_quality, 1) if not math.isnan(avg_sleep_quality) else 0,
            'most_common_theme': most_common_theme_dict,
            'most_common_emotion': most_common_emotion_dict,
            'unique_themes_found': len(set(all_themes)),
            'unique_emotions_found': len(set(all_emotions))
        } 