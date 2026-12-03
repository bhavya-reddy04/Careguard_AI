
import pandas as pd

print("=" * 60)
print("       CAREGUARD AI - TARGET VERIFICATION")
print("=" * 60)

# ---------------------------------
# 1. CLINICAL DISCOVERY DATASET
# ---------------------------------

clinical = pd.read_csv(
    "datasets/clinical/Clinical Data_Discovery_Cohort.csv"
)

print("\n1. CLINICAL DISCOVERY DATASET")

print("\nSex values (including unusual values):")
print(clinical["sex"].value_counts(dropna=False))

print("\nExact unique sex values:")
print([repr(x) for x in clinical["sex"].unique()])

print("\nEvent values:")
print(clinical["Event"].value_counts())

print("\nStage values:")
print(clinical["Stage"].value_counts())

print("\nTime statistics:")
print(clinical["Time"].describe())

# Convert dates properly
clinical["Specimen date"] = pd.to_datetime(
    clinical["Specimen date"],
    errors="coerce"
)

print("\nSpecimen date range:")
print(clinical["Specimen date"].min())
print(clinical["Specimen date"].max())


# ---------------------------------
# 2. CLINICAL VALIDATION DATASET
# ---------------------------------

validation = pd.read_excel(
    "datasets/clinical/Clinical_Data_Validation_Cohort.xlsx"
)

print("\n2. CLINICAL VALIDATION DATASET")

print("\nEvent distribution:")
print(validation["Event (death: 1, alive: 0)"].value_counts())

print("\nMissing value percentages:")
print(
    (validation.isnull().mean() * 100).round(2)
)

print("\nNumeric statistics:")
print(validation.describe())

print("\nUnique values in categorical columns:")

categorical_columns = validation.select_dtypes(
    include=["object", "str"]
).columns

for column in categorical_columns:
    print(f"\n{column}:")
    print(validation[column].value_counts(dropna=False))


# ---------------------------------
# 3. FINANCIAL DATASET
# ---------------------------------

financial = pd.read_csv(
    "datasets/financial/medical_insurance.csv"
)

print("\n3. FINANCIAL DATASET")

print("\nExpenses and premium correlation:")
print(financial[["expenses", "premium"]].corr())

print("\nPremium divided by expenses:")
print(
    (financial["premium"] / financial["expenses"])
    .describe()
)

print("\nFinancial duplicate records:")
print(financial.duplicated().sum())

print("\nExpense statistics:")
print(financial["expenses"].describe())


# ---------------------------------
# 4. SUMMARY
# ---------------------------------

print("\n" + "=" * 60)
print("TARGET VERIFICATION COMPLETED")
print("=" * 60)
