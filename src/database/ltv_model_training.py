import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)


class LTVModelTrainer:

    def train(self, df):

        print("\nTraining LTV Prediction Model...")

        X = df[
            [
                "tenure",
                "MonthlyCharges"
            ]
        ]

        y = df["Total_Spending"]

        X_train, X_test, y_train, y_test = train_test_split(
            X,
            y,
            test_size=0.2,
            random_state=42
        )

        model = RandomForestRegressor(
            n_estimators=100,
            random_state=42
        )

        model.fit(X_train, y_train)

        predictions = model.predict(X_test)

        mae = mean_absolute_error(
            y_test,
            predictions
        )

        mse = mean_squared_error(
            y_test,
            predictions
        )

        r2 = r2_score(
            y_test,
            predictions
        )

        print("\nModel Performance")
        print(f"MAE : {mae:.2f}")
        print(f"MSE : {mse:.2f}")
        print(f"R2 Score : {r2:.4f}")

        joblib.dump(
            model,
            "models/ltv_model.pkl"
        )

        return {
            "MAE": float(mae),
            "MSE": float(mse),
            "R2": float(r2)
        }