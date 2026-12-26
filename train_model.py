
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

import joblib
from pathlib import Path

# Step 1: Load dataset
df = pd.read_csv("data/Crop_recommendation.csv")

# Step 2: Separate input features and output label
X = df.drop("label", axis=1)
y = df["label"]

# Step 3: Split dataset into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Step 4: Create the Random Forest model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Step 5: Train the model
model.fit(X_train, y_train)

# Step 6: Make predictions
y_pred = model.predict(X_test)

# Step 7: Evaluate model
accuracy = accuracy_score(y_test, y_pred)

print("Model Training Completed!")
print("Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# Step 8: Save trained model
Path("models").mkdir(exist_ok=True)

joblib.dump(model, "models/crop_model.pkl")

print("\nModel saved successfully!")