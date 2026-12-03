
import pandas as pd

df = pd.read_csv("datasets/financial/medical_insurance.csv")

print("\n========== FINANCIAL DATA ANALYSIS ==========")

print("\n1. Dataset information:")
print(df.info())

print("\n2. Expense statistics:")
print(df["expenses"].describe())

print("\n3. Premium statistics:")
print(df["premium"].describe())

print("\n4. Gender distribution:")
print(df["gender"].value_counts())

print("\n5. Discount eligibility:")
print(df["discount_eligibility"].value_counts())

print("\n6. Region distribution:")
print(df["region"].value_counts())

print("\n7. Duplicate records:")
print(df.duplicated().sum())

print("\n8. Duplicate rows:")
print(df[df.duplicated(keep=False)])

print("\n========== ANALYSIS COMPLETED ==========")
