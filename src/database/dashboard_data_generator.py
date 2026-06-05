import pandas as pd


class DashboardGenerator:

    def generate(self, df):

        print("Generating Dashboard Reports...")

        segment_summary = (
            df.groupby("Customer_Segment")
            .agg(
                Customers=("Customer_Segment", "count"),
                Avg_Spending=("Total_Spending", "mean")
            )
            .reset_index()
        )

        segment_summary.to_csv(
            "reports/segment_summary.csv",
            index=False
        )

        churn_summary = (
            df.groupby("Churn")
            .size()
            .reset_index(name="Customer_Count")
        )

        churn_summary.to_csv(
            "reports/churn_summary.csv",
            index=False
        )

        print("Dashboard Reports Generated")