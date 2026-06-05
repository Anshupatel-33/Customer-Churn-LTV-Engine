"""
Complete Week 2 Pipeline
Customer Churn Prediction - Feature Engineering & Predictive Modeling

This pipeline integrates with the existing PostgreSQL database setup from Week 1
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sqlalchemy import create_engine
from dotenv import load_dotenv
import sys
import os

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.database.feature_engineering import ChurnFeatureEngineer
from src.database.model_training import ChurnModelTrainer
from src.database.model_explainability import ChurnModelExplainer


def load_data_from_db():
    """
    Load data from PostgreSQL database (Week 1 setup)
    """
    print("Loading data from PostgreSQL database...")
    
    # Load environment variables
    load_dotenv()
    
    # Database credentials
    DB_USER = os.getenv("DB_USER")
    DB_PASSWORD = os.getenv("DB_PASSWORD")
    DB_HOST = os.getenv("DB_HOST")
    DB_PORT = os.getenv("DB_PORT")
    DB_NAME = os.getenv("DB_NAME")
    
    # Create database connection
    DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    engine = create_engine(DATABASE_URL)
    
    # Load data from database
    query = "SELECT * FROM customer_churn"
    df = pd.read_sql(query, engine)
    
    print(f"Dataset loaded: {df.shape[0]} rows, {df.shape[1]} columns")
    return df


def load_data_from_csv():
    """
    Fallback: Load data from CSV if database is not available
    """
    print("Loading data from CSV file...")
    csv_path = "data/raw/customer_churn.csv"
    
    if not os.path.exists(csv_path):
        print(f"Error: Dataset not found at {csv_path}")
        return None
    
    df = pd.read_csv(csv_path)
    print(f"Dataset loaded: {df.shape[0]} rows, {df.shape[1]} columns")
    return df


def preprocess_data(df):
    """
    Basic preprocessing before feature engineering
    """
    print("\nPreprocessing data...")
    
    # Handle TotalCharges conversion
    df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
    df['TotalCharges'].fillna(df['MonthlyCharges'], inplace=True)
    
    # Convert Churn to binary
    if df['Churn'].dtype == 'object':
        df['Churn'] = (df['Churn'] == 'Yes').astype(int)
    
    # Drop customerID if exists
    if 'customerID' in df.columns:
        df = df.drop('customerID', axis=1)
    
    print("Preprocessing completed!")
    return df


def main():
    """
    Main pipeline for Week 2 work
    """
    print("="*60)
    print("WEEK 2: FEATURE ENGINEERING & PREDICTIVE MODELING")
    print("="*60)
    
    # Step 1: Load data (try database first, then CSV)
    try:
        df = load_data_from_db()
    except Exception as e:
        print(f"Database connection failed: {e}")
        print("Falling back to CSV file...")
        df = load_data_from_csv()
        
        if df is None:
            print("Error: Could not load data from database or CSV")
            return
    
    # Preprocess data
    df = preprocess_data(df)
    
    # Step 2: Feature Engineering (Day 1-3)
    print("\n" + "="*60)
    print("DAY 1-3: FEATURE ENGINEERING")
    print("="*60)
    
    feature_engineer = ChurnFeatureEngineer()
    df_engineered = feature_engineer.prepare_features(df, fit=True)
    
    print(f"\nEngineered features created!")
    print(f"Total features: {df_engineered.shape[1]}")
    
    # Split data
    X = df_engineered.drop('Churn', axis=1)
    X = X.fillna(0)

# Also replace inf values if present
    X = X.replace([np.inf, -np.inf], 0)
    y = (df_engineered['Churn'] == 'Yes').astype(int)
    print("\nColumns with missing values:")
    print(X.isnull().sum()[X.isnull().sum() > 0])
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    print(f"\nTrain set: {X_train.shape[0]} samples")
    print(f"Test set: {X_test.shape[0]} samples")
    print(f"Churn rate in train: {y_train.mean():.2%}")
    print(f"Churn rate in test: {y_test.mean():.2%}")
    
    # Step 3: Model Training (Day 4-6)
    print("\n" + "="*60)
    print("DAY 4-6: MODEL TRAINING & EVALUATION")
    print("="*60)
    
    trainer = ChurnModelTrainer()
    results = trainer.train_all_models(X_train, y_train, X_test, y_test)
    
    # Get best model
    best_model_name, best_model = trainer.get_best_model()
    
    # Save models and results
    os.makedirs('models', exist_ok=True)
    os.makedirs('reports', exist_ok=True)
    
    trainer.save_model(
        best_model_name, 
        best_model, 
        f'models/{best_model_name}_week2.pkl'
    )
    trainer.save_results('reports/model_results_week2.json')
    
    # Step 4: Model Explainability with SHAP (Day 7)
    print("\n" + "="*60)
    print("DAY 7: MODEL EXPLAINABILITY WITH SHAP")
    print("="*60)
    
    explainer = ChurnModelExplainer(
    best_model,
    best_model_name
)
    explainer.create_explainer(X_train)
    explainer.calculate_shap_values(X_test)
    
    # Generate SHAP visualizations
    explainer.plot_summary(X_test, 'reports/shap_summary_week2.png')
    explainer.plot_detailed_summary(X_test, 'reports/shap_detailed_week2.png')
    
    # Get feature importance
    feature_importance = explainer.get_feature_importance(X_test)
    feature_importance.to_csv('reports/feature_importance_week2.csv', index=False)
    
    # Generate business insights
    explainer.generate_business_insights(feature_importance)
    
    print("\n" + "="*60)
    print("WEEK 2 PIPELINE COMPLETED SUCCESSFULLY!")
    print("="*60)
    print("\nOutputs generated:")
    print("- models/: Trained models")
    print("- reports/: Evaluation results and SHAP visualizations")


if __name__ == "__main__":
    main()