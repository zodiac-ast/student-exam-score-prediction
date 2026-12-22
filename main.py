import pandas as pd 
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)
import joblib


df = pd.read_csv("data/student-mat.csv", sep=";")


# Separate features and target
X = df.drop(columns=["G1", "G2", "G3"])
y = df["G3"]

# Identify categorical and numerical columns
categorical_cols = X.select_dtypes(include=["object", "str"]).columns
numerical_cols = X.select_dtypes(exclude=["object", "str"]).columns

# Split the raw data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# print("Training shape:", X_train.shape)
# print("Testing shape:", X_test.shape)

# Preprocessing
preprocessor = ColumnTransformer(
    transformers=[
        ("categorical", OneHotEncoder(handle_unknown="ignore"), categorical_cols),
        ("numerical", "passthrough", numerical_cols)
    ]
)

# Create the complete pipeline
final_model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        ("regressor", RandomForestRegressor(
            n_estimators=300,
            max_depth=15,
            min_samples_split=5,
            min_samples_leaf=1,
            random_state=42
        ))
    ]
)

# Train the pipeline
final_model.fit(X_train, y_train)

# print("Model training completed!")


# Make predictions
y_pred = final_model.predict(X_test)

# Calculate evaluation metrics
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

# Display results
# print("Final Model Evaluation")
# print("----------------------")
# print("MAE:", mae)
# print("MSE:", mse)
# print("RMSE:", rmse)
# print("R2 Score:", r2)


# Save the complete pipeline
joblib.dump(
    final_model,
    "models/student_grade_model.pkl"
)

print("Complete model pipeline saved successfully!")