import pandas as pd


class CustomerSegmentation:

    def segment_customers(self, df):

        print("Creating Customer Segments...")

        df["Customer_Segment"] = pd.qcut(
            df["Total_Spending"],
            q=4,
            labels=[
                "Low Value",
                "Medium Value",
                "High Value",
                "Premium Value"
            ]
        )

        print("Customer Segmentation Completed")

        return df