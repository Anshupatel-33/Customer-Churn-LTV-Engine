"""
Model Training Module for Customer Churn Prediction
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from sklearn.metrics import (
    classification_report, 
    confusion_matrix, 
    precision_score, 
    recall_score, 
    f1_score,
    roc_auc_score,
    accuracy_score
)
import joblib
import json


class ChurnModelTrainer:
    def __init__(self):
        self.models = {}
        self.results = {}
        
    def initialize_models(self):
        """
        Initialize classification models
        """
        self.models = {
            'logistic_regression': LogisticRegression(
                max_iter=1000,
                random_state=42,
                class_weight='balanced'
            ),
            'random_forest': RandomForestClassifier(
                n_estimators=100,
                max_depth=10,
                random_state=42,
                class_weight='balanced',
                n_jobs=-1
            ),
            'xgboost': XGBClassifier(
                n_estimators=100,
                max_depth=6,
                learning_rate=0.1,
                random_state=42,
                scale_pos_weight=3,
                use_label_encoder=False,
                eval_metric='logloss'
            )
        }
        
    def train_model(self, model_name, X_train, y_train):
        """
        Train a specific model
        """
        print(f"\nTraining {model_name}...")
        model = self.models[model_name]
        model.fit(X_train, y_train)
        print(f"{model_name} training completed!")
        return model
    
    def evaluate_model(self, model_name, model, X_test, y_test):
        """
        Evaluate model performance with precision, recall, and F1-score
        """
        y_pred = model.predict(X_test)
        y_pred_proba = model.predict_proba(X_test)[:, 1]
        
        # Calculate metrics
        precision = precision_score(y_test, y_pred)
        recall = recall_score(y_test, y_pred)
        f1 = f1_score(y_test, y_pred)
        accuracy = accuracy_score(y_test, y_pred)
        roc_auc = roc_auc_score(y_test, y_pred_proba)
        
        # Store results
        self.results[model_name] = {
            'precision': precision,
            'recall': recall,
            'f1_score': f1,
            'accuracy': accuracy,
            'roc_auc': roc_auc,
            'confusion_matrix': confusion_matrix(y_test, y_pred).tolist(),
            'classification_report': classification_report(y_test, y_pred, output_dict=True)
        }
        
        # Print results
        print(f"\n{'='*50}")
        print(f"Results for {model_name}")
        print(f"{'='*50}")
        print(f"Precision: {precision:.4f}")
        print(f"Recall: {recall:.4f}")
        print(f"F1-Score: {f1:.4f}")
        print(f"Accuracy: {accuracy:.4f}")
        print(f"ROC-AUC: {roc_auc:.4f}")
        print(f"\nConfusion Matrix:")
        print(confusion_matrix(y_test, y_pred))
        print(f"\nClassification Report:")
        print(classification_report(y_test, y_pred))
        
        return self.results[model_name]
    
    def train_all_models(self, X_train, y_train, X_test, y_test):
        """
        Train and evaluate all models
        """
        self.initialize_models()
        
        for model_name in self.models.keys():
            # Train model
            trained_model = self.train_model(model_name, X_train, y_train)
            
            # Evaluate model
            self.evaluate_model(model_name, trained_model, X_test, y_test)
        
        return self.results
    
    def get_best_model(self):
        """
        Get the best performing model based on F1-score
        """
        best_model_name = max(self.results, key=lambda x: self.results[x]['f1_score'])
        best_f1 = self.results[best_model_name]['f1_score']
        
        print(f"\n{'='*50}")
        print(f"Best Model: {best_model_name}")
        print(f"F1-Score: {best_f1:.4f}")
        print(f"{'='*50}")
        
        return best_model_name, self.models[best_model_name]
    
    def save_model(self, model_name, model, filepath):
        """
        Save trained model to disk
        """
        joblib.dump(model, filepath)
        print(f"\nModel saved to {filepath}")
    
    def save_results(self, filepath):
        """
        Save evaluation results to JSON
        """
        with open(filepath, 'w') as f:
            json.dump(self.results, f, indent=4)
        print(f"Results saved to {filepath}")


if __name__ == "__main__":
    print("Model Training Module - Week 2 Day 4-6")
    print("Training Logistic Regression, Random Forest, and XGBoost models")