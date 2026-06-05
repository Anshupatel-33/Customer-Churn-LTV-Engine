"""
Model Explainability Module using SHAP
"""

import pandas as pd
import numpy as np
import shap
import matplotlib.pyplot as plt
import joblib


class ChurnModelExplainer:
    def __init__(self, model, model_name):
        self.model = model
        self.model_name = model_name
        self.explainer = None
        self.shap_values = None
        
    def create_explainer(self, X_train):
        """
        Create SHAP explainer based on model type
        """
        print(f"\nCreating SHAP explainer for {self.model_name}...")
        
        if self.model_name == 'xgboost':
            self.explainer = shap.TreeExplainer(self.model)
        elif self.model_name == 'random_forest':
            self.explainer = shap.TreeExplainer(self.model)
        elif self.model_name == 'logistic_regression':
            self.explainer = shap.LinearExplainer(self.model, X_train)
        else:
            # Fallback to KernelExplainer for other models
            self.explainer = shap.KernelExplainer(
                self.model.predict_proba, 
                shap.sample(X_train, 100)
            )
        
        print("SHAP explainer created successfully!")
        
    def calculate_shap_values(self, X_test):
        """
        Calculate SHAP values for test data
        """
        print("\nCalculating SHAP values...")
        
        if self.model_name in ['xgboost', 'random_forest']:
            self.shap_values = self.explainer.shap_values(X_test)
            # For binary classification, get values for positive class
            if isinstance(self.shap_values, list):
                self.shap_values = self.shap_values[1]
        else:
            self.shap_values = self.explainer.shap_values(X_test)
        
        print("SHAP values calculated!")
        return self.shap_values
    
    def plot_summary(self, X_test, save_path=None):
        """
        Create SHAP summary plot showing feature importance
        """
        print("\nGenerating SHAP summary plot...")
        
        plt.figure(figsize=(10, 8))
        shap.summary_plot(
            self.shap_values, 
            X_test, 
            plot_type="bar",
            show=False
        )
        
        if save_path:
            plt.savefig(save_path, bbox_inches='tight', dpi=300)
            print(f"Summary plot saved to {save_path}")
        
        plt.close()
    
    def plot_detailed_summary(self, X_test, save_path=None):
        """
        Create detailed SHAP summary plot with feature values
        """
        print("\nGenerating detailed SHAP summary plot...")
        
        plt.figure(figsize=(10, 8))
        shap.summary_plot(
            self.shap_values, 
            X_test,
            show=False
        )
        
        if save_path:
            plt.savefig(save_path, bbox_inches='tight', dpi=300)
            print(f"Detailed summary plot saved to {save_path}")
        
        plt.close()
    
    def get_feature_importance(self, X_test):

        shap_vals = np.array(self.shap_values)

        print("SHAP shape:", shap_vals.shape)
        print("Features:", len(X_test.columns))

    # Handle 3D SHAP output
        if len(shap_vals.shape) == 3:
            shap_vals = shap_vals[:, :, 1]

        importance = np.abs(shap_vals).mean(axis=0)

        print("Importance shape:", importance.shape)

        feature_importance = pd.DataFrame({
        'feature': list(X_test.columns),
        'importance': list(importance)
    })

        feature_importance = feature_importance.sort_values(
        by='importance',
        ascending=False
    )

        return feature_importance
    
    def explain_single_prediction(self, X_test, index=0, save_path=None):
        """
        Explain a single prediction using SHAP force plot
        """
        print(f"\nGenerating explanation for prediction at index {index}...")
        
        shap.initjs()
        
        if self.model_name in ['xgboost', 'random_forest']:
            expected_value = self.explainer.expected_value
            if isinstance(expected_value, list):
                expected_value = expected_value[1]
        else:
            expected_value = self.explainer.expected_value
        
        # Create force plot
        shap.force_plot(
            expected_value,
            self.shap_values[index],
            X_test.iloc[index],
            matplotlib=True,
            show=False
        )
        
        if save_path:
            plt.savefig(save_path, bbox_inches='tight', dpi=300)
            print(f"Force plot saved to {save_path}")
        
        plt.close()
    
    def generate_business_insights(self, feature_importance):
        """
        Generate business insights from SHAP analysis
        """
        print("\n" + "="*50)
        print("Business Insights for Stakeholders")
        print("="*50)
        
        top_features = feature_importance.head(5)
        
        print("\nTop 5 Most Important Factors for Customer Churn:")
        for idx, row in top_features.iterrows():
            print(f"{idx+1}. {row['feature']}: {row['importance']:.4f}")
        
        print("\nRecommendations:")
        print("- Focus retention campaigns on customers with high-risk profiles")
        print("- Monitor and improve features with highest churn impact")
        print("- Develop targeted interventions based on feature importance")
        
        return top_features


if __name__== "_main_":
    print("Model Explainability Module - Week 2 Day 7")
    print("Implementing SHAP values for feature importance analysis")