"""
Training script to train and save the spam detection model
Run this script before starting the Flask application
Uses ensemble learning for better accuracy
"""

import os
import sys
from pathlib import Path
import numpy as np

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

from models.spam_model import SpamDetectionModel

def main():
    """Main function to train the model with improved accuracy"""
    
    # Paths
    data_path = os.path.join(os.path.dirname(__file__), '..', 'spam.csv')
    model_save_path = os.path.join(os.path.dirname(__file__), 'models', 'spam_detector.pkl')
    
    # Check if data exists
    if not os.path.exists(data_path):
        print(f"Error: Dataset not found at {data_path}")
        print("Please ensure spam.csv is in the parent directory")
        print(f"Expected location: {os.path.abspath(data_path)}")
        return False
    
    print("\n" + "=" * 70)
    print("SPAM DETECTION MODEL TRAINING")
    print("Using Ensemble Learning (Naive Bayes + SVM + Random Forest)")
    print("=" * 70 + "\n")
    print(f"Data source:     {data_path}")
    print(f"Model will be saved to: {model_save_path}\n")
    
    try:
        # Initialize and train the model
        model = SpamDetectionModel()
        
        # Load data
        print("Loading dataset...")
        messages, labels = model.load_data(data_path)
        
        if messages is None or labels is None:
            raise ValueError("Failed to load data")
        
        print(f"✓ Dataset loaded: {len(messages)} emails")
        print(f"  - Spam: {np.sum(labels)} emails ({np.sum(labels)/len(labels)*100:.1f}%)")
        print(f"  - Ham: {len(labels) - np.sum(labels)} emails\n")
        
        # Train the model
        print("Training ensemble model...")
        print("This may take 2-5 minutes depending on your system.\n")
        metrics = model.train(messages, labels)
        
        # Save the model
        print("Saving model...")
        model.save_model(model_save_path)
        
        print("\n" + "=" * 70)
        print("✓ TRAINING COMPLETED SUCCESSFULLY!")
        print("=" * 70)
        
        print("\nPERFORMANCE METRICS:")
        print("-" * 70)
        print(f"  Accuracy:     {metrics['accuracy']:.2%}   ← Main metric")
        print(f"  Precision:    {metrics['precision']:.2%}   ← False positives")
        print(f"  Recall:       {metrics['recall']:.2%}   ← Detects spam")
        print(f"  F1-Score:     {metrics['f1_score']:.2%}   ← Balance")
        print(f"  ROC-AUC:      {metrics['roc_auc']:.2%}   ← Quality")
        print(f"  Cross-Val:    {metrics['cv_mean']:.2%} ± {metrics['cv_std']:.2%}")
        print("-" * 70)
        
        print("\nNext steps:")
        print("  1. Run Flask app: python app/app.py")
        print("  2. Test model: python test_model.py")
        print("  3. Open browser: http://localhost:5000\n")
        
        return True
        
    except Exception as e:
        print("\n" + "=" * 70)
        print("ERROR DURING TRAINING:")
        print("=" * 70)
        print(str(e))
        print("=" * 70 + "\n")
        import traceback
        traceback.print_exc()
        return False

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)
