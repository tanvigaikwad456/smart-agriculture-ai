
import pandas as pd

# Load the dataset
df = pd.read_csv("data/Crop_recommendation.csv")

# Display first 5 rows
print("First 5 rows:")
print(df.head())

# Display dataset size
print("\nDataset shape:")
print(df.shape)

# Display column names
print("\nColumn names:")
print(df.columns)

# Display information about the dataset
print("\nDataset information:")
df.info()

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Display crop names
print("\nAvailable crops:")
print(df["label"].unique())