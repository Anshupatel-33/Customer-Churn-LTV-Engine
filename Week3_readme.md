# Customer Churn & Lifetime Value (LTV) Engine

## Project Overview

The Customer Churn & Lifetime Value (LTV) Engine is an end-to-end Data Analytics and Machine Learning project designed to help businesses identify customers who are likely to churn and estimate the future value of customers.

The project combines:

* Customer Churn Prediction
* Customer Lifetime Value (LTV) Prediction
* Customer Segmentation
* Feature Engineering
* Model Explainability using SHAP
* SQL-based Business Analytics
* Dashboard Data Generation

The objective is to assist businesses in customer retention, revenue optimization, and strategic decision-making.

---

## Project Duration

### Week 1: Data Ingestion & Database Setup

* Data loading from CSV
* PostgreSQL database connection
* Database schema creation
* Data validation and preprocessing
* ETL pipeline setup

### Week 2: Feature Engineering & Churn Prediction

* Feature engineering
* Data preprocessing
* Churn prediction models
* Model evaluation
* SHAP explainability analysis
* Feature importance generation

### Week 3: Customer Lifetime Value (LTV) Prediction

* LTV feature engineering
* Customer segmentation
* Revenue analysis
* LTV prediction model
* Dashboard dataset generation
* SQL analytics reports

---

## Technology Stack

### Programming Language

* Python

### Database

* PostgreSQL

### Libraries

* Pandas
* NumPy
* Scikit-Learn
* SHAP
* SQLAlchemy
* Joblib
* Matplotlib

### Version Control

* Git
* GitHub

---

## Project Structure

```text
Customer-Churn-LTV-Engine/

│
├── data/
│   ├── raw/
│   │   └── customer_churn.csv
│   │
│   └── processed/
│       └── ltv_dataset.csv
│
├── models/
│   ├── random_forest_week2.pkl
│   └── ltv_model.pkl
│
├── reports/
│   ├── model_results_week2.json
│   ├── feature_importance_week2.csv
│   ├── shap_summary_week2.png
│   ├── shap_detailed_week2.png
│   ├── segment_summary.csv
│   ├── churn_summary.csv
│   └── ltv_results.json
│
├── sql/
│   ├── churn_analysis.sql
│   ├── revenue_analysis.sql
│   ├── customer_segments.sql
│   ├── ltv_analysis.sql
│   └── business_insights.sql
│
├── src/
│   └── database/
│       ├── db_connection.py
│       ├── load_data.py
│       ├── feature_engineering.py
│       ├── model_training.py
│       ├── model_explainability.py
│       ├── ltv_feature_engineering.py
│       ├── customer_segmentation.py
│       ├── ltv_model_training.py
│       └── dashboard_data_generator.py
│
├── notebooks/
│   └── churn_analysis.ipynb
│
├── week2_pipeline.py
├── week3_pipeline.py
├── requirements.txt
├── README.md
└── LICENSE
```

---

## Dataset Information

### Source Dataset

File:

```text
data/raw/customer_churn.csv
```

Dataset contains customer information including:

* Customer ID
* Gender
* Senior Citizen
* Partner
* Dependents
* Tenure
* Phone Service
* Internet Service
* Contract Type
* Payment Method
* Monthly Charges
* Total Charges
* Churn Status

---

## Generated Datasets

### 1. LTV Dataset

File:

```text
data/processed/ltv_dataset.csv
```

Generated Features:

* Total_Spending
* Avg_Monthly_Spend
* Revenue_Category
* Customer_Segment

---

## Machine Learning Models

### Churn Prediction Model

Purpose:

Predict whether a customer will churn.

Algorithm:

* Random Forest Classifier

Output:

```text
models/random_forest_week2.pkl
```

---

### LTV Prediction Model

Purpose:

Predict Customer Lifetime Value.

Algorithm:

* Random Forest Regressor

Output:

```text
models/ltv_model.pkl
```

---

## Reports Generated

### Model Evaluation Report

```text
reports/model_results_week2.json
```

Contains:

* Accuracy
* Precision
* Recall
* F1 Score
* ROC-AUC Score

---

### Feature Importance Report

```text
reports/feature_importance_week2.csv
```

Contains:

* Feature Name
* SHAP Importance Score

---

### Segment Summary

```text
reports/segment_summary.csv
```

Contains:

* Customer Segment
* Customer Count
* Average Spending

---

### Churn Summary

```text
reports/churn_summary.csv
```

Contains:

* Churn Status
* Customer Count

---

### LTV Metrics

```text
reports/ltv_results.json
```

Contains:

* MAE
* MSE
* R² Score

---

## SQL Analytics

### churn_analysis.sql

Provides:

* Churn counts
* Churn percentage
* Contract-wise churn analysis

### revenue_analysis.sql

Provides:

* Total revenue
* Revenue by service type
* Revenue by contract type

### customer_segments.sql

Provides:

* Customer segmentation
* Segment-wise spending analysis

### ltv_analysis.sql

Provides:

* Estimated customer LTV
* High-value customer identification

### business_insights.sql

Provides:

* Churn risk analysis
* Senior citizen churn trends
* Payment method analysis

---

## How to Run the Project

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Week 2 Pipeline

```bash
python week2_pipeline.py
```

### Run Week 3 Pipeline

```bash
python week3_pipeline.py
```

---

## Outputs Generated

After successful execution:

```text
models/
reports/
data/processed/
```

will contain trained models, reports, visualizations, and processed datasets.

---

## Future Enhancements

### Week 4

* Power BI Dashboard
* Interactive Data Visualization
* Streamlit Web Application
* Model Deployment
* Business Intelligence Dashboard
* Final Project Documentation

---

## Author

Customer Churn & Lifetime Value Engine

Data Analytics and Machine Learning Project

Built using Python, PostgreSQL, SQL, and Scikit-Learn.
