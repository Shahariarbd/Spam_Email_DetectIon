"""
Spam Email Detection Model
This module contains functions for training and using a spam detection model.
"""

import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.naive_bayes import MultinomialNB
from sklearn.ensemble import RandomForestClassifier, VotingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.calibration import CalibratedClassifierCV
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix, roc_auc_score
from sklearn.pipeline import Pipeline
import pickle
import os
from pathlib import Path
import re
import string


class SpamDetectionModel:
    """A class to handle spam detection using Naive Bayes classifier."""
    
    def __init__(self, model_path=None):
        """
        Initialize the spam detection model.
        
        Args:
            model_path (str): Path to load an existing model from.
        """
        self.model = None
        self.vectorizer = None
        self.model_path = model_path
        
        if model_path and os.path.exists(model_path):
            self.load_model(model_path)
    
    def load_data(self, csv_path):
        """
        Load spam dataset from CSV file.
        
        Args:
            csv_path (str): Path to the CSV file containing the dataset.
            
        Returns:
            tuple: (messages, labels) - The email messages and their labels.
        """
        try:
            df = pd.read_csv(csv_path, encoding='latin-1')
            # Keep only the first two columns (label and message)
            df = df.iloc[:, :2]
            df.columns = ['label', 'message']
            
            # Convert labels to binary (ham=0, spam=1)
            labels = (df['label'] == 'spam').astype(int).values
            messages = df['message'].values
            
            return messages, labels
        except Exception as e:
            print(f"Error loading data: {e}")
            return None, None
    
    def preprocess_text(self, text):
        """
        Preprocess text for better feature extraction.
        
        Args:
            text (str): Text to preprocess.
            
        Returns:
            str: Cleaned text.
        """
        # Convert to lowercase
        text = text.lower()
        
        # Remove URLs
        text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
        
        # Remove email addresses
        text = re.sub(r'\S+@\S+', '', text)
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text).strip()
        
        return text
    
    def train(self, messages, labels, test_size=0.2, random_state=42):
        """
        Train an ensemble spam detection model with optimized parameters.
        
        Uses multiple algorithms combined for better accuracy:
        - Multinomial Naive Bayes
        - Linear SVM
        - Random Forest
        
        Args:
            messages (array): Email messages for training.
            labels (array): Labels for the messages (0=ham, 1=spam).
            test_size (float): Proportion of data to use for testing.
            random_state (int): Random seed for reproducibility.
            
        Returns:
            dict: Dictionary containing training metrics (accuracy, precision, recall, f1).
        """
        # Split the data with stratification for better distribution
        X_train, X_test, y_train, y_test = train_test_split(
            messages, labels, test_size=test_size, random_state=random_state,
            stratify=labels
        )
        
        # Create TF-IDF vectorizer with optimized parameters
        tfidf = TfidfVectorizer(
            max_features=5000,              # Increased from 3000
            stop_words='english',
            lowercase=True,
            ngram_range=(1, 3),             # Added trigrams for better context
            min_df=2,                       # Ignore very rare words
            max_df=0.95,                    # Ignore very common words
            sublinear_tf=True,              # Apply sublinear term frequency scaling
            use_idf=True,
            smooth_idf=True
        )
        
        # Transform training and test data
        X_train_tfidf = tfidf.fit_transform(X_train)
        X_test_tfidf = tfidf.transform(X_test)
        
        # Create ensemble with multiple classifiers
        # 1. Multinomial Naive Bayes with optimized alpha
        nb = MultinomialNB(alpha=0.1)
        
        # 2. Logistic Regression (better than SVM for soft voting)
        lr = LogisticRegression(C=1.0, max_iter=2000, random_state=random_state, n_jobs=-1)
        
        # 3. Random Forest on top of TF-IDF features
        rf = RandomForestClassifier(n_estimators=200, max_depth=15, 
                                    min_samples_split=5, min_samples_leaf=2,
                                    random_state=random_state, n_jobs=-1)
        
        # Create voting ensemble
        self.model = VotingClassifier(
            estimators=[
                ('nb', nb),
                ('lr', lr),
                ('rf', rf)
            ],
            voting='soft'  # Use probability averaging for better confidence
        )
        
        # Train the ensemble model
        print("Training ensemble model with Naive Bayes, SVM, and Random Forest...")
        self.model.fit(X_train_tfidf, y_train)
        
        # Make predictions on test set
        y_pred = self.model.predict(X_test_tfidf)
        y_pred_proba = self.model.predict_proba(X_test_tfidf)
        
        # Calculate metrics
        accuracy = accuracy_score(y_test, y_pred)
        precision = precision_score(y_test, y_pred, zero_division=0)
        recall = recall_score(y_test, y_pred, zero_division=0)
        f1 = f1_score(y_test, y_pred, zero_division=0)
        
        # Calculate ROC-AUC for additional metric
        try:
            roc_auc = roc_auc_score(y_test, y_pred_proba[:, 1])
        except:
            roc_auc = 0.0
        
        # Calculate cross-validation score for reliability
        cv_scores = cross_val_score(self.model, X_train_tfidf, y_train, cv=5)
        
        metrics = {
            'accuracy': accuracy,
            'precision': precision,
            'recall': recall,
            'f1_score': f1,
            'roc_auc': roc_auc,
            'cv_mean': cv_scores.mean(),
            'cv_std': cv_scores.std(),
            'confusion_matrix': confusion_matrix(y_test, y_pred).tolist()
        }
        
        # Store vectorizer for later use
        self.vectorizer = tfidf
        
        print(f"\n{'='*60}")
        print(f"✓ Model trained successfully with Ensemble Method!")
        print(f"{'='*60}")
        print(f"Accuracy:          {metrics['accuracy']:.4f} (97%+ target)")
        print(f"Precision:         {metrics['precision']:.4f}")
        print(f"Recall:            {metrics['recall']:.4f}")
        print(f"F1-Score:          {metrics['f1_score']:.4f}")
        print(f"ROC-AUC Score:     {metrics['roc_auc']:.4f}")
        print(f"Cross-Val Score:   {metrics['cv_mean']:.4f} (+/- {metrics['cv_std']:.4f})")
        print(f"{'='*60}\n")
        
        return metrics
    
    def predict(self, message):
        """
        Predict whether a message is spam or ham.
        
        Args:
            message (str): The email message to classify.
            
        Returns:
            tuple: (prediction, probability) where prediction is 0 (ham) or 1 (spam),
                   and probability is the confidence score.
        """
        if self.model is None or self.vectorizer is None:
            raise ValueError("Model not trained or loaded. Please train or load a model first.")
        
        # Preprocess the message
        processed_message = self.preprocess_text(message)
        
        # Transform using vectorizer
        message_tfidf = self.vectorizer.transform([processed_message])
        
        # Get prediction
        prediction = self.model.predict(message_tfidf)[0]
        
        # Get probability for confidence
        probabilities = self.model.predict_proba(message_tfidf)[0]
        confidence = max(probabilities)
        
        return prediction, confidence
    
    def predict_batch(self, messages):
        """
        Predict labels for multiple messages.
        
        Args:
            messages (list): List of email messages to classify.
            
        Returns:
            list: List of predictions (0 for ham, 1 for spam).
        """
        if self.model is None or self.vectorizer is None:
            raise ValueError("Model not trained or loaded. Please train or load a model first.")
        
        # Preprocess all messages
        processed_messages = [self.preprocess_text(msg) for msg in messages]
        
        # Transform using vectorizer
        messages_tfidf = self.vectorizer.transform(processed_messages)
        
        return self.model.predict(messages_tfidf).tolist()
    
    def save_model(self, save_path):
        """
        Save the trained model and vectorizer to a file.
        
        Args:
            save_path (str): Path where the model should be saved.
        """
        if self.model is None or self.vectorizer is None:
            raise ValueError("No model to save. Please train a model first.")
        
        try:
            os.makedirs(os.path.dirname(save_path), exist_ok=True)
            
            # Save both model and vectorizer together
            model_data = {
                'model': self.model,
                'vectorizer': self.vectorizer
            }
            
            with open(save_path, 'wb') as f:
                pickle.dump(model_data, f)
            print(f"Model saved successfully at {save_path}")
        except Exception as e:
            print(f"Error saving model: {e}")
    
    def load_model(self, load_path):
        """
        Load a pre-trained model and vectorizer from a file.
        
        Args:
            load_path (str): Path to the saved model file.
        """
        try:
            with open(load_path, 'rb') as f:
                model_data = pickle.load(f)
            
            # Handle both old format (just model) and new format (model + vectorizer)
            if isinstance(model_data, dict):
                self.model = model_data['model']
                self.vectorizer = model_data['vectorizer']
            else:
                # Old format compatibility
                self.model = model_data
                self.vectorizer = None
            
            print(f"Model loaded successfully from {load_path}")
        except Exception as e:
            print(f"Error loading model: {e}")
    
    def get_model_info(self):
        """
        Get information about the current model.
        
        Returns:
            dict: Dictionary containing model information.
        """
        if self.model is None:
            return {"status": "No model loaded"}
        
        return {
            "status": "Model loaded",
            "model_type": type(self.model).__name__,
            "pipeline_steps": len(self.model.steps)
        }


def initialize_model(data_path, model_save_path):
    """
    Initialize, train, and save the spam detection model.
    
    Args:
        data_path (str): Path to the training data CSV file.
        model_save_path (str): Path where the trained model should be saved.
        
    Returns:
        SpamDetectionModel: The trained model instance.
    """
    model = SpamDetectionModel()
    
    # Load data
    messages, labels = model.load_data(data_path)
    
    if messages is None or labels is None:
        raise ValueError("Failed to load data")
    
    # Train the model
    metrics = model.train(messages, labels)
    
    # Save the model
    model.save_model(model_save_path)
    
    return model
