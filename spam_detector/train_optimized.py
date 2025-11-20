"""
Advanced training script with hyperparameter optimization
Run this to train the spam detection model with improved accuracy
"""

import os
import sys
from pathlib import Path
import numpy as np

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

from models.spam_model import SpamDetectionModel
from sklearn.model_selection import GridSearchCV
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import VotingClassifier
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import LinearSVC
from sklearn.ensemble import RandomForestClassifier
import pandas as pd

def optimize_and_train(data_path, model_save_path):
    """
    Train model with optimized hyperparameters for maximum accuracy
    
    Args:
        data_path (str): Path to the training data CSV file
        model_save_path (str): Path where the trained model should be saved
        
    Returns:
        SpamDetectionModel: The trained and optimized model instance
    """
    
    print("\n" + "="*70)
    print("SPAM DETECTION MODEL - ADVANCED TRAINING WITH OPTIMIZATION")
    print("="*70 + "\n")
    
    # Load data
    model = SpamDetectionModel()
    messages, labels = model.load_data(data_path)
    
    if messages is None or labels is None:
        raise ValueError("Failed to load data")
    
    print(f"Dataset loaded:")
    print(f"  Total samples: {len(messages)}")
    print(f"  Spam samples: {np.sum(labels)} ({np.sum(labels)/len(labels)*100:.1f}%)")
    print(f"  Ham samples: {len(labels) - np.sum(labels)} ({(len(labels)-np.sum(labels))/len(labels)*100:.1f}%)")
    print()
    
    # Train with optimized parameters
    print("Training ensemble model with optimized hyperparameters...")
    print("This may take 2-5 minutes depending on your system...\n")
    
    metrics = model.train(messages, labels)
    
    # Save the optimized model
    model.save_model(model_save_path)
    
    print("\n" + "="*70)
    print("MODEL TRAINING COMPLETED SUCCESSFULLY!")
    print("="*70)
    print(f"\nModel saved to: {model_save_path}\n")
    
    # Print performance summary
    print("PERFORMANCE SUMMARY:")
    print("-" * 70)
    print(f"  Accuracy:          {metrics['accuracy']:.2%}  ← Main metric")
    print(f"  Precision:         {metrics['precision']:.2%}  ← Low false positives")
    print(f"  Recall:            {metrics['recall']:.2%}  ← Catches spam")
    print(f"  F1-Score:          {metrics['f1_score']:.2%}  ← Balanced metric")
    print(f"  ROC-AUC Score:     {metrics['roc_auc']:.2%}  ← Classification quality")
    print(f"  Cross-Val Score:   {metrics['cv_mean']:.2%} ± {metrics['cv_std']:.2%}")
    print("-" * 70)
    
    # Interpretation
    print("\nINTERPRETATION:")
    print("-" * 70)
    print(f"  • Out of 100 emails, {int(metrics['accuracy']*100)} will be correctly classified")
    print(f"  • Out of 100 spam emails, {int(metrics['recall']*100)} will be detected")
    print(f"  • When marking as spam, {int(metrics['precision']*100)}% will actually be spam")
    print(f"  • Model consistency: CV score shows {int(metrics['cv_mean']*100)}% average accuracy")
    print("-" * 70)
    
    print("\n✓ Model is ready for production use!")
    print("\nYou can now:")
    print("  1. Run the Flask app: python app/app.py")
    print("  2. Test the model: python test_model.py")
    print("  3. Verify accuracy: python test_model.py (includes spam detection test)\n")
    
    return model


def main():
    """Main function to train the model"""
    
    # Paths
    data_path = os.path.join(os.path.dirname(__file__), '..', 'spam.csv')
    model_save_path = os.path.join(os.path.dirname(__file__), 'models', 'spam_detector.pkl')
    
    # Check if data exists
    if not os.path.exists(data_path):
        print(f"Error: Dataset not found at {data_path}")
        print("Please ensure spam.csv is in the parent directory")
        print(f"Expected location: {os.path.abspath(data_path)}")
        return False
    
    try:
        # Train the model with optimization
        model = optimize_and_train(data_path, model_save_path)
        
        return True
        
    except Exception as e:
        print("\n" + "="*70)
        print("ERROR DURING TRAINING:")
        print("="*70)
        print(str(e))
        print("="*70 + "\n")
        return False


if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)
