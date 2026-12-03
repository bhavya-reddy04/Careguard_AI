
import pandas as pd

# Load clinical dataset
df = pd.read_csv(
    "datasets/clinical/Clinical Data_Discovery_Cohort.csv"
)

print("\n========== CLINICAL DATA ANALYSIS ==========")

print("\n1. Patient status distribution:")
print(df["Dead or Alive"].value_counts())

print("\n2. Event distribution:")
print(df["Event"].value_counts())

print("\n3. Event and patient status comparison:")
print(pd.crosstab(df["Event"], df["Dead or Alive"]))

print("\n4. Time statistics:")
print(df["Time"].describe())

print("\n5. Disease stage distribution:")
print(df["Stage"].value_counts())

print("\n6. Sex distribution:")
print(df["sex"].value_counts())

print("\n7. Date information:")
print("Specimen date range:")
print(df["Specimen date"].min(), "to",
      df["Specimen date"].max())

print("\n========== ANALYSIS COMPLETED ==========")
