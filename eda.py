
import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv("data/Crop_recommendation.csv")

# 1. Basic dataset information
print("Dataset Shape:", df.shape)

print("\nDataset Columns:")
print(df.columns.tolist())

print("\nFirst 5 Rows:")
print(df.head())

# 2. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 3. Count each crop
crop_counts = df["label"].value_counts()

print("\nCrop Distribution:")
print(crop_counts)

# 4. Visualize crop distribution
plt.figure(figsize=(12, 6))

crop_counts.plot(kind="bar")

plt.title("Distribution of Crop Types")
plt.xlabel("Crop Name")
plt.ylabel("Number of Samples")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

# 5. Analyze soil nutrients
print("\nSoil Nutrient Statistics:")
print(df[["N", "P", "K"]].describe())

# 6. Analyze environmental conditions
print("\nEnvironmental Statistics:")
print(df[["temperature", "humidity", "ph", "rainfall"]].describe())
