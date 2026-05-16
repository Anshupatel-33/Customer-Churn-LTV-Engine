# Customer Churn Prediction & Lifetime Value (LTV) Engine

## Project Overview

This project is an end-to-end analytics engineering and exploratory data analysis (EDA) pipeline built for customer churn prediction and customer lifetime value (LTV) analysis in a telecom/subscription-based business environment.

The system ingests customer behavioral and billing data into PostgreSQL, performs SQL-based analytics, executes preprocessing pipelines using Python, and generates business insights through data visualization.

---

# Objectives

* Analyze customer churn behavior
* Identify key churn-driving factors
* Build a scalable analytics workflow
* Create a PostgreSQL-backed data pipeline
* Prepare the dataset for future machine learning modeling
* Establish the foundation for churn prediction and LTV forecasting

---

# Tech Stack

| Category             | Technology          |
| -------------------- | ------------------- |
| Programming Language | Python              |
| Database             | PostgreSQL          |
| Database Connector   | SQLAlchemy          |
| PostgreSQL Driver    | psycopg2            |
| Data Analysis        | Pandas              |
| Visualization        | Seaborn, Matplotlib |
| Notebook Environment | Jupyter Notebook    |
| Version Control      | Git & GitHub        |
| IDE                  | VS Code             |

---

# Project Structure

```bash
customer-churn-ltv-engine/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   └── churn_analysis.ipynb
│
├── reports/
├── screenshots/
├── sql/
│
├── src/
│   ├── database/
│   │   ├── db_connection.py
│   │   └── load_data.py
│   │
│   ├── preprocessing/
│   ├── models/
│   └── utils/
│
├── .env
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Week 1 Workflow Completed

## 1. Project Setup

* VS Code environment setup
* Virtual environment configuration
* Git and GitHub integration

## 2. PostgreSQL Setup

* PostgreSQL installation
* Database creation
* SQLAlchemy integration
* Secure `.env` configuration

## 3. Data Ingestion Pipeline

* CSV dataset ingestion
* Pandas to PostgreSQL pipeline
* SQL validation workflow

## 4. SQL-Based EDA

Performed analysis using PostgreSQL queries:

* Churn distribution
* Contract type vs churn
* Internet service vs churn
* Monthly charges analysis
* Tenure analysis
* Payment method analysis
* Senior citizen analysis

## 5. Data Cleaning & Preprocessing

* Missing value handling
* Datatype normalization
* `TotalCharges` conversion to numeric
* Duplicate validation

## 6. Visualization & Analytics

Generated visualizations for:

* Churn distribution
* Contract vs churn
* Internet service vs churn
* Monthly charges vs churn
* Tenure vs churn
* Correlation heatmap

---

# Key Business Insights

## 1. Month-to-Month Customers Churn More

Customers with month-to-month contracts exhibit significantly higher churn rates compared to long-term contract users.

## 2. Fiber Optic Users Show Higher Churn

Fiber optic customers demonstrate elevated churn behavior, potentially indicating pricing or service-quality concerns.

## 3. High Monthly Charges Increase Churn Risk

Customers paying higher monthly fees tend to churn more frequently.

## 4. New Customers Are More Likely to Churn

Low-tenure customers represent the highest churn-risk segment.

## 5. Long-Term Customers Generate Higher Value

Customers with longer tenure contribute significantly higher total revenue.

---

# Database Configuration

Create a `.env` file in the project root:

```env
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=customer_churn_db
```

---

# Installation & Setup

## Clone Repository

```bash
git clone <repository_url>
cd customer-churn-ltv-engine
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

---

## Activate Virtual Environment

### Windows PowerShell

```powershell
.\venv\Scripts\Activate.ps1
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Run Database Connection

```bash
python src/database/db_connection.py
```

---

# Run Data Ingestion Pipeline

```bash
python src/database/load_data.py
```

---

# Future Scope (Week 2+)

* Feature engineering
* Churn prediction models
* Model evaluation metrics
* XGBoost implementation
* SHAP explainability
* LTV forecasting
* FastAPI deployment
* Dashboard development

---

# Dataset

Dataset used:

* IBM Telco Customer Churn Dataset

Contains:

* Customer demographics
* Service subscriptions
* Billing information
* Contract information
* Churn labels

---

# Author

Anshu Patel

---

# License

This project is developed for educational and analytics engineering practice purposes.
