"""
Dream Analyzer Routes
"""

from flask import Blueprint, render_template, request, jsonify, redirect, url_for
from app.models.dream_analyzer import DreamAnalyzer
from app.models.sentiment_analyzer import SentimentAnalyzer
from app.models.pattern_detector import PatternDetector
from app.models.dream_model import Dream
from app.models.image_generator import DreamImageGenerator
from app import db
import json
from datetime import datetime
from flask_login import login_user, logout_user, login_required, current_user
from app.models.user import User
from werkzeug.security import generate_password_hash

# Create blueprints
main_bp = Blueprint('main', __name__)
api_bp = Blueprint('api', __name__)

# Initialize analyzers
dream_analyzer = DreamAnalyzer()
sentiment_analyzer = SentimentAnalyzer()
pattern_detector = PatternDetector()
image_generator = DreamImageGenerator()

@main_bp.route('/')
def index():
    """Main dashboard page"""
    return render_template('index.html')

@main_bp.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        data = request.form
        email = data.get('email')
        password = data.get('password')
        if not email or not password:
            return render_template('signup.html', error='Email and password required')
        if User.query.filter_by(email=email).first():
            return render_template('signup.html', error='Email already registered')
        user = User()
        user.email = email
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        login_user(user)
        return redirect(url_for('main.dashboard'))
    return render_template('signup.html')

@main_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        data = request.form
        email = data.get('email')
        password = data.get('password')
        user = User.query.filter_by(email=email).first()
        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for('main.dashboard'))
        return render_template('login.html', error='Invalid email or password')
    return render_template('login.html')

@main_bp.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('main.login'))

@main_bp.route('/add_dream', methods=['GET', 'POST'])
@login_required
def add_dream():
    """Add new dream entry"""
    if request.method == 'POST':
        data = request.get_json()
        
        # Convert date string to Python date object
        try:
            dream_date = datetime.strptime(data.get('date'), '%Y-%m-%d').date()
        except (ValueError, TypeError):
            dream_date = datetime.now().date()
        
        # Analyze the dream
        description = data.get('description', '')
        analysis = dream_analyzer.analyze_dream(description)
        sentiment = sentiment_analyzer.analyze_sentiment(description)
        
        # Get the image path from frontend (already generated during analysis)
        image_path = data.get('image_path')
        
        # Create new dream entry
        dream = Dream(
            title=data.get('title', ''),
            description=description,
            date=dream_date,
            mood=data.get('mood', 'neutral'),
            sleep_quality=data.get('sleep_quality', 5),
            user_id=current_user.id,
            themes=json.dumps(analysis.get('themes', [])),
            emotions=json.dumps(analysis.get('emotions', [])),
            sentiment_score=sentiment.get('score', 0),
            sentiment_label=sentiment.get('label', 'neutral'),
            image_path=image_path
        )
        db.session.add(dream)
        db.session.commit()
        
        return jsonify({'success': True, 'dream_id': dream.id})
    
    return render_template('add_dream.html')

@main_bp.route('/dashboard')
@login_required
def dashboard():
    """Analytics dashboard"""
    dreams = Dream.query.filter_by(user_id=current_user.id).order_by(Dream.date.desc()).limit(50).all()
    return render_template('dashboard.html', dreams=dreams)

@main_bp.route('/patterns')
def patterns():
    """Pattern analysis page"""
    return render_template('patterns.html')

@main_bp.route('/manage_dreams')
@login_required
def manage_dreams():
    """Manage all dreams page"""
    dreams = Dream.query.filter_by(user_id=current_user.id).order_by(Dream.date.desc()).all()
    return render_template('manage_dreams.html', dreams=dreams)

@api_bp.route('/dreams')
def get_dreams():
    """API endpoint to get all dreams"""
    dreams = Dream.query.order_by(Dream.date.desc()).all()
    return jsonify([dream.to_dict() for dream in dreams])

@api_bp.route('/analyze_patterns')
def analyze_patterns():
    """API endpoint for pattern analysis"""
    dreams = Dream.query.all()
    
    if not dreams:
        return jsonify({'error': 'No dreams found'})
    
    patterns = pattern_detector.detect_patterns(dreams)
    return jsonify(patterns)

@api_bp.route('/sentiment_trends')
def sentiment_trends():
    """API endpoint for sentiment analysis trends"""
    dreams = Dream.query.order_by(Dream.date).all()
    
    if not dreams:
        return jsonify({'error': 'No dreams found'})
    
    trends = sentiment_analyzer.analyze_trends(dreams)
    return jsonify(trends)

@api_bp.route('/theme_analysis')
def theme_analysis():
    """API endpoint for theme analysis"""
    dreams = Dream.query.all()
    
    if not dreams:
        return jsonify({'error': 'No dreams found'})
    
    themes = dream_analyzer.analyze_themes(dreams)
    return jsonify(themes)

@api_bp.route('/dreams/<int:dream_id>', methods=['DELETE'])
def delete_dream(dream_id):
    """API endpoint to delete a dream by ID"""
    try:
        dream = Dream.query.get_or_404(dream_id)
        db.session.delete(dream)
        db.session.commit()
        return jsonify({'success': True, 'message': 'Dream deleted successfully'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Failed to delete dream', 'message': str(e)}), 500

@api_bp.route('/generate_dream_image', methods=['POST'])
@login_required
def generate_dream_image():
    """Generate an image from dream description"""
    try:
        data = request.get_json()
        dream_description = data.get('description', '')
        dream_title = data.get('title', '')
        
        if not dream_description:
            return jsonify({'error': 'Dream description is required'}), 400
        
        # Generate the image
        image_path = image_generator.generate_dream_image(dream_description, dream_title)
        
        if image_path:
            return jsonify({
                'success': True,
                'image_path': image_path,
                'message': 'Dream image generated successfully!'
            })
        else:
            return jsonify({
                'error': 'Failed to generate image. Please try again.'
            }), 500
            
    except Exception as e:
        return jsonify({
            'error': 'Error generating image',
            'message': str(e)
        }), 500

@api_bp.route('/analyze_dream', methods=['POST'])
def analyze_dream_api():
    """Analyze a dream and return analysis results (no save, no image)"""
    try:
        data = request.get_json()
        description = data.get('description', '')
        if not description or len(description) < 10:
            return jsonify({'success': False, 'error': 'Dream description too short.'}), 400
        analysis = dream_analyzer.analyze_dream(description)
        sentiment = sentiment_analyzer.analyze_sentiment(description)
        return jsonify({
            'success': True,
            'themes': analysis.get('themes', []),
            'emotions': analysis.get('emotions', []),
            'sentiment_score': sentiment.get('score', 0),
            'sentiment_label': sentiment.get('label', 'neutral')
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@api_bp.route('/analyze_dream_with_image', methods=['POST'])
def analyze_dream_with_image():
    """Analyze a dream and generate image, return both analysis and image path"""
    try:
        data = request.get_json()
        description = data.get('description', '')
        title = data.get('title', '')
        
        if not description or len(description) < 10:
            return jsonify({'success': False, 'error': 'Dream description too short.'}), 400
        
        # Analyze the dream
        analysis = dream_analyzer.analyze_dream(description)
        sentiment = sentiment_analyzer.analyze_sentiment(description)
        
        # Generate the image
        image_path = image_generator.generate_dream_image(description, title)
        
        return jsonify({
            'success': True,
            'themes': analysis.get('themes', []),
            'emotions': analysis.get('emotions', []),
            'sentiment_score': sentiment.get('score', 0),
            'sentiment_label': sentiment.get('label', 'neutral'),
            'image_path': image_path
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500 