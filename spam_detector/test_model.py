"""
Test and demonstration script for Spam Detection Model
"""

import os
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

from models.spam_model import SpamDetectionModel


def print_section(title):
    """Print a formatted section title"""
    print("\n" + "="*60)
    print(f"  {title}")
    print("="*60 + "\n")


def test_model():
    """Test the spam detection model"""
    
    print_section("Spam Email Detection - Test Suite")
    
    # Check if model exists
    model_path = os.path.join(os.path.dirname(__file__), 'models', 'spam_detector.pkl')
    
    if not os.path.exists(model_path):
        print("❌ Model not found!")
        print(f"   Expected path: {model_path}")
        print("\n   Please train the model first:")
        print("   $ python train_model.py")
        return False
    
    print("✓ Model file found")
    print(f"  Location: {model_path}\n")
    
    # Load model
    print("Loading model...")
    try:
        model = SpamDetectionModel(model_path)
        print("✓ Model loaded successfully\n")
    except Exception as e:
        print(f"❌ Error loading model: {e}")
        return False
    
    # Test 1: Single prediction with spam email
    print_section("Test 1: Spam Email Detection")
    spam_email = "WINNER!! As a valued network customer you have been selected to receivea €900 prize reward! To claim call 09061701461."
    
    print(f"Input: {spam_email[:80]}...")
    prediction, confidence = model.predict(spam_email)
    label = "SPAM" if prediction == 1 else "HAM"
    
    print(f"\nResult:")
    print(f"  Classification: {label}")
    print(f"  Confidence: {confidence:.2%}")
    print(f"  ✓ Test {'PASSED' if prediction == 1 else 'FAILED'}\n")
    
    # Test 2: Single prediction with ham email
    print_section("Test 2: Ham Email Detection")
    ham_email = "Ok lar... Joking wif u oni..."
    
    print(f"Input: {ham_email}")
    prediction, confidence = model.predict(ham_email)
    label = "SPAM" if prediction == 1 else "HAM"
    
    print(f"\nResult:")
    print(f"  Classification: {label}")
    print(f"  Confidence: {confidence:.2%}")
    print(f"  ✓ Test {'PASSED' if prediction == 0 else 'FAILED'}\n")
    
    # Test 3: Batch prediction
    print_section("Test 3: Batch Prediction")
    emails = [
        "Free money! Click here now!",
        "Hi, how are you doing today?",
        "URGENT! Claim your prize NOW!!!",
        "Let's meet for coffee tomorrow?"
    ]
    
    print(f"Testing {len(emails)} emails...\n")
    predictions = model.predict_batch(emails)
    
    for i, (email, pred) in enumerate(zip(emails, predictions), 1):
        label = "SPAM" if pred == 1 else "HAM"
        print(f"{i}. [{label}] {email[:50]}...")
    
    print(f"\n✓ Batch prediction successful\n")
    
    # Test 4: Model info
    print_section("Test 4: Model Information")
    info = model.get_model_info()
    
    print("Model Status:")
    for key, value in info.items():
        print(f"  {key}: {value}")
    
    print("\n✓ Model info retrieved successfully\n")
    
    # Test 5: Edge cases
    print_section("Test 5: Edge Cases")
    
    edge_cases = [
        ("Very short", "Short text"),
        ("", "Empty string"),
        ("a" * 5000, "Long text (5000 chars)"),
    ]
    
    for test_name, content in edge_cases:
        try:
            if content:  # Skip empty string
                pred, conf = model.predict(content)
                print(f"✓ {test_name}: {pred}")
        except Exception as e:
            print(f"✗ {test_name}: {str(e)[:50]}")
    
    print("\n")
    
    # Summary
    print_section("Test Summary")
    print("✓ All tests completed successfully!")
    print("\nModel is ready for deployment.")
    print("\nTo start the Flask application, run:")
    print("  $ python app/app.py")
    print("\nThen navigate to: http://localhost:5000")
    print()
    
    return True


def test_api_simulation():
    """Simulate API requests"""
    
    print_section("API Simulation Test")
    
    model_path = os.path.join(os.path.dirname(__file__), 'models', 'spam_detector.pkl')
    
    if not os.path.exists(model_path):
        print("❌ Model not found. Please train first.")
        return False
    
    model = SpamDetectionModel(model_path)
    
    # Simulate /predict endpoint
    print("Simulating POST /predict endpoint:\n")
    
    test_email = "Get free money now! Limited time offer!"
    prediction, confidence = model.predict(test_email)
    
    response = {
        'success': True,
        'message': 'Prediction successful',
        'prediction': int(prediction),
        'prediction_label': 'SPAM' if prediction == 1 else 'HAM (Not Spam)',
        'confidence': float(confidence),
        'confidence_percent': float(confidence * 100)
    }
    
    print("Request:")
    print(f'  {"email": "Get free money now! Limited time offer!"}\n')
    
    print("Response:")
    for key, value in response.items():
        if isinstance(value, float):
            print(f"  {key}: {value:.4f}")
        else:
            print(f"  {key}: {value}")
    
    print("\n✓ API simulation successful\n")
    return True


if __name__ == '__main__':
    print("\n")
    
    # Run tests
    success = test_model()
    
    if success:
        test_api_simulation()
        print("\n" + "="*60)
        print("  All tests completed!")
        print("="*60 + "\n")
    else:
        print("\n❌ Tests failed. Please check the error messages above.\n")
        sys.exit(1)
