import pandas as pd

df = pd.read_csv('DataAnalyst.csv')

print("Shape:", df.shape)
print("\nColumns:", df.columns.tolist())
print("\nFirst few rows:")
print(df.head())
print("\nMissing values:")
print(df.isnull().sum())