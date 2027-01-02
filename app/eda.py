import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

file_path = BASE_DIR / "data" / "tickets" / "support_tickets.csv"

df = pd.read_csv(file_path)

print("\n===== FIRST FIVE RECORDS =====")
print(df.head())

print("\n===== DATASET SHAPE =====")
print(df.shape)

print("\n===== DATASET INFORMATION =====")
print(df.info())

print("\n===== STATISTICAL SUMMARY =====")
print(df.describe(include="all"))

print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

print("\n===== CATEGORY DISTRIBUTION =====")
print(df["category"].value_counts())

print("\n===== PRIORITY DISTRIBUTION =====")
print(df["priority"].value_counts())

print("\n===== AVERAGE RESOLUTION TIME BY CATEGORY =====")
print(df.groupby("category")["resolution_hours"].mean())

print("\n===== AVERAGE RESOLUTION TIME BY PRIORITY =====")
print(df.groupby("priority")["resolution_hours"].mean())

print("Duplicate rows:", df.duplicated().sum())

print("Negative resolution hours:",
      (df["resolution_hours"] < 0).sum())

print("Unique priorities:")
print(df["priority"].unique())