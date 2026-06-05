import pandas as pd
import numpy as np


class LTVFeatureEngineer:

    def create_ltv_features(self, df):

        print("Creating LTV Features...")

        # Total Spending
        df["Total_Spending"] = (
            df["MonthlyCharges"] * df["tenure"]
        )

        # Average Monthly Spend
        df["Avg_Monthly_Spend"] = (
            df["Total_Spending"] /
            (df["tenure"] + 1)
        )

        # Revenue Category
        df["Revenue_Category"] = pd.cut(
            df["Total_Spending"],
            bins=[0, 500, 2000, 5000, np.inf],
            labels=[
                "Low",
                "Medium",
                "High",
                "Premium"
            ]
        )

        print("LTV Features Created Successfully")

        return df