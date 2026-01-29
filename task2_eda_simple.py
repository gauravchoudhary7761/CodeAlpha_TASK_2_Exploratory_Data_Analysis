import pandas as pd
import matplotlib.pyplot as plt

print("\nStarting EDA Task 2...")

# Load dataset
file_name = "eda_dataset.csv"

df = pd.read_csv(file_name)

print("\nDataset Loaded Successfully!")

# Basic Info
print("\nDataset Information:")
print(df.info())

# Show first 5 rows
print("\nFirst 5 Rows:")
print(df.head())

# Check Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# Statistical Summary
print("\nStatistical Summary:")
print(df.describe())

# Salary Distribution Graph
plt.figure(figsize=(7,5))
plt.hist(df["Salary"])
plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Count")
plt.savefig("salary_distribution.png")
plt.close()

# Experience Distribution Graph
plt.figure(figsize=(7,5))
plt.hist(df["Experience"])
plt.title("Experience Distribution")
plt.xlabel("Experience (Years)")
plt.ylabel("Count")
plt.savefig("experience_distribution.png")
plt.close()

print("\nGraphs Saved Successfully!")
print("Files created:")
print("salary_distribution.png")
print("experience_distribution.png")

print("\nTASK 2 EDA COMPLETED SUCCESSFULLY!")
