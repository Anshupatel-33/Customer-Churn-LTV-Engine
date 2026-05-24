"""
Feature Engineering Module for Customer Churn Prediction
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, StandardScaler


class ChurnFeatureEngineer:
    def __init__(self):
        self.label_encoders = {}
        self.scaler = StandardScaler()
        
    def create_features(self, df):
        """
        Engineer new features from the Telco dataset
        """
        df = df.copy()
        
        # Feature 1: Average monthly usage vs base charge ratio
        df['usage_to_charge_ratio'] = df['MonthlyCharges'] / (df['TotalCharges'] / df['tenure'] + 1)
        
        # Feature 2: Revenue per month of tenure
        df['revenue_per_tenure'] = df['TotalCharges'] / (df['tenure'] + 1)
        
        # Feature 3: Contract value indicator
        df['is_high_value'] = (df['MonthlyCharges'] > df['MonthlyCharges'].median()).astype(int)
        
        # Feature 4: Service bundle count
        service_cols = ['PhoneService', 'InternetService', 'OnlineSecurity', 
                       'OnlineBackup', 'DeviceProtection', 'TechSupport', 
                       'StreamingTV', 'StreamingMovies']
        df['service_count'] = 0
        for col in service_cols:
            if col in df.columns:
                df['service_count'] += (df[col] == 'Yes').astype(int)
        
        # Feature 5: Tenure categories
        df['tenure_category'] = pd.cut(df['tenure'], 
                                       bins=[0, 12, 24, 48, 72],
                                       labels=['0-1yr', '1-2yr', '2-4yr', '4+yr'])
        
        # Feature 6: Monthly charge categories
        df['charge_category'] = pd.cut(df['MonthlyCharges'],
                                       bins=[0, 35, 70, 100, 150],
                                       labels=['low', 'medium', 'high', 'premium'])
        
        # Feature 7: Payment method risk score
        payment_risk = {
            'Electronic check': 3,
            'Mailed check': 2,
            'Bank transfer (automatic)': 1,
            'Credit card (automatic)': 1
        }
        if 'PaymentMethod' in df.columns:
            df['payment_risk_score'] = df['PaymentMethod'].map(payment_risk).fillna(2)
        
        # Feature 8: Contract stability score
        contract_score = {
            'Month-to-month': 1,
            'One year': 2,
            'Two year': 3
        }
        if 'Contract' in df.columns:
            df['contract_stability'] = df['Contract'].map(contract_score).fillna(1)
        
        return df
    
    def encode_categorical_features(self, df, fit=True):
        """
        Encode categorical variables
        """
        df = df.copy()
        categorical_cols = df.select_dtypes(include=['object', 'category']).columns
        
        for col in categorical_cols:
            if col != 'Churn':  # Don't encode target variable yet
                if fit:
                    self.label_encoders[col] = LabelEncoder()
                    df[col] = self.label_encoders[col].fit_transform(df[col].astype(str))
                else:
                    if col in self.label_encoders:
                        df[col] = self.label_encoders[col].transform(df[col].astype(str))
        
        return df
    
    def scale_features(self, df, fit=True):
        """
        Scale numerical features
        """
        df = df.copy()
        numerical_cols = ['tenure', 'MonthlyCharges', 'TotalCharges', 
                         'usage_to_charge_ratio', 'revenue_per_tenure']
        
        existing_cols = [col for col in numerical_cols if col in df.columns]
        
        if fit:
            df[existing_cols] = self.scaler.fit_transform(df[existing_cols])
        else:
            df[existing_cols] = self.scaler.transform(df[existing_cols])
        
        return df
    
    def prepare_features(self, df, fit=True):
        """
        Complete feature preparation pipeline
        """
        # Create new features
        df = self.create_features(df)
        
        # Encode categorical variables
        df = self.encode_categorical_features(df, fit=fit)
        
        # Scale numerical features
        df = self.scale_features(df, fit=fit)
        
        return df


if __name__ == "__main__":
    print("Feature Engineering Module - Week 2 Day 1-3")
    print("This module creates advanced features for churn prediction")