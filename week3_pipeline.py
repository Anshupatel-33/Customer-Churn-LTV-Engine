import os
import json
import pandas as pd

from src.database.ltv_feature_engineering import LTVFeatureEngineer
from src.database.customer_segmentation import CustomerSegmentation
from src.database.ltv_model_training import LTVModelTrainer
from src.database.dashboard_data_generator import DashboardGenerator


def main():

    print("=" * 60)
    print("WEEK 3 : CUSTOMER LIFETIME VALUE ENGINE")
    print("=" * 60)

    os.makedirs("reports", exist_ok=True)
    os.makedirs("models", exist_ok=True)
    os.makedirs("data/processed", exist_ok=True)

    df = pd.read_csv(
        "data/raw/customer_churn.csv"
    )

    print(f"Dataset Loaded : {df.shape}")

    # Feature Engineering
    feature_engineer = LTVFeatureEngineer()

    df = feature_engineer.create_ltv_features(df)

    # Customer Segmentation
    segmenter = CustomerSegmentation()

    df = segmenter.segment_customers(df)

    # LTV Model Training
    trainer = LTVModelTrainer()

    results = trainer.train(df)

    # Dashboard Reports
    dashboard = DashboardGenerator()

    dashboard.generate(df)

    # Save Dataset
    df.to_csv(
        "data/processed/ltv_dataset.csv",
        index=False
    )

    # Save Metrics
    with open(
        "reports/ltv_results.json",
        "w"
    ) as f:
        json.dump(
            results,
            f,
            indent=4
        )

    print("\nWeek 3 Completed Successfully")
    print("Outputs Generated:")
    print("- models/ltv_model.pkl")
    print("- reports/segment_summary.csv")
    print("- reports/churn_summary.csv")
    print("- reports/ltv_results.json")
    print("- data/processed/ltv_dataset.csv")


if __name__ == "__main__":
    main()