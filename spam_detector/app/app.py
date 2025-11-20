"""
Flask application for Spam Email Detection System
"""

from flask import Flask, render_template, request, jsonify
import os
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from models.spam_model import SpamDetectionModel

# Initialize Flask application
app = Flask(__name__)
app.config['JSON_SORT_KEYS'] = False

# Initialize the spam detection model
MODEL_PATH = os.path.join(os.path.dirname(__file__), '..', 'models', 'spam_detector.pkl')
spam_model = None

def init_model():
    """Initialize the spam detection model."""
    global spam_model
    spam_model = SpamDetectionModel(MODEL_PATH if os.path.exists(MODEL_PATH) else None)
    return spam_model

@app.before_request
def before_request():
    """Initialize model before first request if not already done."""
    global spam_model
    if spam_model is None:
        init_model()

@app.route('/', methods=['GET'])
def index():
    """Render the home page."""
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    """
    API endpoint to predict if an email is spam.
    
    Expected JSON format:
    {
        "email": "email message text"
    }
    
    Returns:
    {
        "success": bool,
        "message": str,
        "prediction": int (0 for ham, 1 for spam),
        "prediction_label": str,
        "confidence": float,
        "confidence_percent": float
    }
    """
    try:
        # Get the email text from request
        data = request.get_json()
        
        if not data or 'email' not in data:
            return jsonify({
                'success': False,
                'message': 'No email text provided',
                'error': 'Missing "email" field in request'
            }), 400
        
        email_text = data['email'].strip()
        
        if not email_text:
            return jsonify({
                'success': False,
                'message': 'Email text cannot be empty',
                'error': 'Please provide email text'
            }), 400
        
        if spam_model.model is None:
            return jsonify({
                'success': False,
                'message': 'Model not initialized',
                'error': 'Please train the model first'
            }), 500
        
        # Make prediction
        prediction, confidence = spam_model.predict(email_text)
        
        # Prepare response
        response = {
            'success': True,
            'message': 'Prediction successful',
            'prediction': int(prediction),
            'prediction_label': 'SPAM' if prediction == 1 else 'HAM (Not Spam)',
            'confidence': float(confidence),
            'confidence_percent': float(confidence * 100)
        }
        
        return jsonify(response), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': 'Error processing request',
            'error': str(e)
        }), 500

@app.route('/predict_batch', methods=['POST'])
def predict_batch():
    """
    API endpoint to predict multiple emails at once.
    
    Expected JSON format:
    {
        "emails": ["email1", "email2", ...]
    }
    
    Returns:
    {
        "success": bool,
        "message": str,
        "predictions": [
            {
                "email": str,
                "prediction": int,
                "prediction_label": str
            },
            ...
        ]
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'emails' not in data:
            return jsonify({
                'success': False,
                'message': 'No emails provided',
                'error': 'Missing "emails" field in request'
            }), 400
        
        emails = data['emails']
        
        if not isinstance(emails, list) or len(emails) == 0:
            return jsonify({
                'success': False,
                'message': 'Invalid emails format',
                'error': 'Please provide a list of emails'
            }), 400
        
        if spam_model.model is None:
            return jsonify({
                'success': False,
                'message': 'Model not initialized',
                'error': 'Please train the model first'
            }), 500
        
        # Make predictions
        predictions_list = spam_model.predict_batch(emails)
        
        # Prepare response
        predictions = []
        for email, pred in zip(emails, predictions_list):
            predictions.append({
                'email': email,
                'prediction': int(pred),
                'prediction_label': 'SPAM' if pred == 1 else 'HAM (Not Spam)'
            })
        
        response = {
            'success': True,
            'message': f'Successfully predicted {len(predictions)} emails',
            'predictions': predictions
        }
        
        return jsonify(response), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': 'Error processing request',
            'error': str(e)
        }), 500

@app.route('/status', methods=['GET'])
def status():
    """
    Get the current status of the application and model.
    
    Returns:
    {
        "success": bool,
        "status": str,
        "model_info": dict
    }
    """
    try:
        if spam_model is None:
            return jsonify({
                'success': False,
                'status': 'Model not initialized',
                'model_info': {}
            }), 500
        
        model_info = spam_model.get_model_info()
        
        return jsonify({
            'success': True,
            'status': 'Application is running',
            'model_info': model_info
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'status': 'Error retrieving status',
            'error': str(e)
        }), 500

@app.errorhandler(404)
def not_found_error(error):
    """Handle 404 errors."""
    return jsonify({
        'success': False,
        'message': 'Endpoint not found',
        'error': str(error)
    }), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    return jsonify({
        'success': False,
        'message': 'Internal server error',
        'error': str(error)
    }), 500

if __name__ == '__main__':
    # Initialize model
    init_model()
    
    # Run the application
    app.run(debug=True, host='0.0.0.0', port=5000)
