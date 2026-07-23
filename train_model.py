import pandas as pd

from sklearn.model_selection import train_test_split

from sklearn.ensemble import RandomForestClassifier

import joblib
# Load dataset
data = pd.read_csv("healthdata.csv")
# Inputs
X = data[["glucose", "haemoglobin", "cholesterol"]]
# Output column
y = data["diabetes"]

# Split dataset into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Create a model to test the data
model = RandomForestClassifier()
# Train model
model.fit(X_train, y_train)

# Save model
joblib.dump(model, "health_prediction_model.pkl")

print("Model trained successfully!")