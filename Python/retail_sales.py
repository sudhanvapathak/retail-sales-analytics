import pandas as pd
import numpy as np
from datetime import datetime

print("=" * 80)
print("RETAIL SALES DATA CLEANING & PREPARATION")
print("=" * 80)

# ========== STEP 1: LOAD RAW DATA ==========
print("\n" + "=" * 80)
print("STEP 1: LOADING RAW DATA")
print("=" * 80)

raw_path = "retail_sales_dataset.csv"  
df = pd.read_csv(raw_path)

print(f"\n✓ File loaded successfully")
print(f"  Original shape: {df.shape[0]} rows × {df.shape[1]} columns")
print(f"\nFirst 5 rows of data:")
print(df.head())
print(f"\nData types before cleaning:")
print(df.dtypes)
print(f"\nDataFrame info:")
df.info()

# ========== STEP 2: DISPLAY COLUMN NAMES ==========
print("\n" + "=" * 80)
print("STEP 2: ORIGINAL COLUMN NAMES")
print("=" * 80)
print(f"Columns found in CSV:")
for i, col in enumerate(df.columns, 1):
    print(f"  {i}. '{col}'")

# ========== STEP 3: STANDARDIZE COLUMN NAMES ==========
print("\n" + "=" * 80)
print("STEP 3: STANDARDIZING COLUMN NAMES")
print("=" * 80)

# Create a mapping of old names to new names
original_columns = df.columns.tolist()
df.columns = (
    df.columns
    .str.strip()                    # Remove leading/trailing spaces
    .str.lower()                    # Convert to lowercase
    .str.replace(" ", "_")          # Replace spaces with underscores
    .str.replace("/", "_")          # Replace slashes with underscores
    .str.replace("(", "")           # Remove parentheses
    .str.replace(")", "")
)

print(f"\nColumn mapping:")
for old, new in zip(original_columns, df.columns):
    if old != new:
        print(f"  '{old}' → '{new}'")
    else:
        print(f"  '{old}' (unchanged)")

print(f"\nNew columns:")
print(df.columns.tolist())

# ========== STEP 4: CHECK FOR DUPLICATE ROWS ==========
print("\n" + "=" * 80)
print("STEP 4: CHECKING FOR DUPLICATE ROWS")
print("=" * 80)

duplicates_before = df.duplicated().sum()
print(f"Duplicate rows found: {duplicates_before}")

if duplicates_before > 0:
    print(f"Removing {duplicates_before} duplicate rows...")
    df = df.drop_duplicates()
    print(f"✓ Duplicates removed")
    print(f"  New shape: {df.shape}")
else:
    print(f"✓ No duplicates found - data is clean")

# ========== STEP 5: CHECK MISSING VALUES ==========
print("\n" + "=" * 80)
print("STEP 5: CHECKING FOR MISSING VALUES")
print("=" * 80)

missing_summary = df.isnull().sum()
missing_pct = (df.isnull().sum() / len(df) * 100).round(2)

print(f"Missing values per column:")
print("-" * 60)
for col in df.columns:
    missing_count = missing_summary[col]
    missing_percentage = missing_pct[col]
    if missing_count > 0:
        print(f"  {col:30} : {missing_count:6} rows ({missing_percentage:6.2f}%)")
    else:
        print(f"  {col:30} : {missing_count:6} rows (✓ complete)")

# ========== STEP 6: HANDLE MISSING VALUES ==========
print("\n" + "=" * 80)
print("STEP 6: HANDLING MISSING VALUES")
print("=" * 80)

# Define critical columns that must have data
critical_columns = [col for col in ["transaction_id", "date", "quantity", "price_per_unit", "total_amount"] 
                    if col in df.columns]

print(f"\nCritical columns (rows with missing values will be dropped):")
for col in critical_columns:
    print(f"  - {col}")

# Drop rows with missing critical values
rows_before = len(df)
for col in critical_columns:
    if df[col].isnull().sum() > 0:
        print(f"\n  Dropping {df[col].isnull().sum()} rows with missing '{col}'")
        df = df.dropna(subset=[col])

rows_after = len(df)
print(f"\nRows removed due to missing critical data: {rows_before - rows_after}")
print(f"Shape after: {df.shape}")

# Fill missing values in text columns (Gender, Product Category, Customer ID, etc.)
print(f"\nFilling missing values in text columns with 'Unknown':")
text_columns = df.select_dtypes(include=['object']).columns.tolist()
for col in text_columns:
    if df[col].isnull().sum() > 0:
        print(f"  - {col}: {df[col].isnull().sum()} rows")
        df[col] = df[col].fillna("Unknown")

# Fill missing Age with median
if "age" in df.columns and df["age"].isnull().sum() > 0:
    median_age = df["age"].median()
    print(f"\nFilling missing 'age' values with median age ({median_age:.1f})")
    print(f"  Missing values: {df['age'].isnull().sum()}")
    df["age"] = df["age"].fillna(median_age)

print(f"✓ All missing values handled")
print(f"  Final shape: {df.shape}")

# ========== STEP 7: FIX DATA TYPES ==========
print("\n" + "=" * 80)
print("STEP 7: FIXING DATA TYPES")
print("=" * 80)

# Convert Date column to datetime
if "date" in df.columns:
    print(f"\nConverting 'date' to datetime format...")
    original_date_type = df["date"].dtype
    
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    
    bad_dates = df["date"].isnull().sum()
    if bad_dates > 0:
        print(f"  ⚠️  Warning: {bad_dates} rows have unparseable dates")
        print(f"  Removing these rows...")
        df = df.dropna(subset=["date"])
    
    print(f"  ✓ Converted from {original_date_type} to datetime64[ns]")
    print(f"  Date range: {df['date'].min()} to {df['date'].max()}")

# Convert numeric columns
numeric_columns = ["transaction_id", "quantity", "price_per_unit", "total_amount", "age"]
numeric_to_convert = [col for col in numeric_columns if col in df.columns]

print(f"\nConverting numeric columns:")
for col in numeric_to_convert:
    original_type = df[col].dtype
    
    # For transaction_id, try to convert to int first
    if col == "transaction_id":
        df[col] = pd.to_numeric(df[col], errors="coerce").astype("Int64", errors="ignore")
    else:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    
    bad_values = df[col].isnull().sum()
    if bad_values > 0:
        print(f"  ⚠️  {col}: {bad_values} rows have unparseable values")
    else:
        print(f"  ✓ {col}: converted from {original_type}")

print(f"\nData types after conversion:")
print(df.dtypes)

# ========== STEP 8: REMOVE INVALID RECORDS ==========
print("\n" + "=" * 80)
print("STEP 8: REMOVING INVALID RECORDS")
print("=" * 80)

rows_before_validation = len(df)

# Remove rows with 0 or negative quantity
if "quantity" in df.columns:
    invalid_qty = (df["quantity"] <= 0).sum()
    if invalid_qty > 0:
        print(f"Removing {invalid_qty} rows with quantity ≤ 0")
        df = df[df["quantity"] > 0]

# Remove rows with 0 or negative price
if "price_per_unit" in df.columns:
    invalid_price = (df["price_per_unit"] <= 0).sum()
    if invalid_price > 0:
        print(f"Removing {invalid_price} rows with price_per_unit ≤ 0")
        df = df[df["price_per_unit"] > 0]

# Remove rows with 0 or negative total amount
if "total_amount" in df.columns:
    invalid_amount = (df["total_amount"] <= 0).sum()
    if invalid_amount > 0:
        print(f"Removing {invalid_amount} rows with total_amount ≤ 0")
        df = df[df["total_amount"] > 0]

# Remove rows with invalid age (< 10 or > 120)
if "age" in df.columns:
    invalid_age = ((df["age"] < 10) | (df["age"] > 120)).sum()
    if invalid_age > 0:
        print(f"Removing {invalid_age} rows with age < 10 or > 120")
        df = df[(df["age"] >= 10) & (df["age"] <= 120)]

rows_removed = rows_before_validation - len(df)
print(f"\nTotal rows removed: {rows_removed}")
print(f"Final shape: {df.shape}")

# ========== STEP 9: FEATURE ENGINEERING ==========
print("\n" + "=" * 80)
print("STEP 9: FEATURE ENGINEERING (Creating New Columns)")
print("=" * 80)

print(f"\nCreating derived columns from existing data:")

# Extract date components
if "date" in df.columns:
    print(f"\n  From 'date' column:")
    df["year"] = df["date"].dt.year
    print(f"    ✓ year (e.g., 2023)")
    
    df["month"] = df["date"].dt.month
    print(f"    ✓ month (1-12)")
    
    df["day"] = df["date"].dt.day
    print(f"    ✓ day (1-31)")
    
    df["quarter"] = df["date"].dt.quarter
    print(f"    ✓ quarter (Q1-Q4)")
    
    df["month_name"] = df["date"].dt.strftime("%B")
    print(f"    ✓ month_name (January, February, etc.)")
    
    df["day_of_week"] = df["date"].dt.day_name()
    print(f"    ✓ day_of_week (Monday, Tuesday, etc.)")
    
    df["week_of_year"] = df["date"].dt.isocalendar().week
    print(f"    ✓ week_of_year (1-52)")

# Create age groups
if "age" in df.columns:
    print(f"\n  From 'age' column:")
    df["age_group"] = pd.cut(
        df["age"],
        bins=[0, 20, 30, 40, 50, 60, 100],
        labels=["<20", "20-30", "30-40", "40-50", "50-60", "60+"],
        right=False
    )
    print(f"    ✓ age_group (bins: <20, 20-30, 30-40, 40-50, 50-60, 60+)")
    print(f"      Distribution:")
    age_dist = df["age_group"].value_counts().sort_index()
    for age_range, count in age_dist.items():
        pct = (count / len(df) * 100)
        print(f"        {age_range}: {count:6} ({pct:5.1f}%)")

# Create price range categories
if "price_per_unit" in df.columns:
    print(f"\n  From 'price_per_unit' column:")
    
    # Define price bins based on actual data distribution
    price_min = df["price_per_unit"].min()
    price_max = df["price_per_unit"].max()
    price_median = df["price_per_unit"].median()
    
    print(f"    Price statistics:")
    print(f"      Min: ${price_min:.2f}, Max: ${price_max:.2f}, Median: ${price_median:.2f}")
    
    df["price_range"] = pd.cut(
        df["price_per_unit"],
        bins=[0, 50, 100, 200, 500, float('inf')],
        labels=["Budget (<50)", "Economy (50-100)", "Mid-range (100-200)", "Premium (200-500)", "Luxury (500+)"],
        right=False
    )
    print(f"    ✓ price_range (Budget, Economy, Mid-range, Premium, Luxury)")
    print(f"      Distribution:")
    price_dist = df["price_range"].value_counts().sort_index()
    for price_cat, count in price_dist.items():
        pct = (count / len(df) * 100)
        print(f"        {price_cat}: {count:6} ({pct:5.1f}%)")

# Verify data consistency: quantity × price ≈ total_amount
if {"quantity", "price_per_unit", "total_amount"}.issubset(df.columns):
    print(f"\n  Data consistency check:")
    df["calculated_amount"] = df["quantity"] * df["price_per_unit"]
    
    # Calculate difference
    difference = df["total_amount"] - df["calculated_amount"]
    abs_difference = difference.abs()
    
    print(f"    Verifying: quantity × price_per_unit = total_amount")
    print(f"      Mean difference: ${difference.mean():.2f}")
    print(f"      Median difference: ${difference.median():.2f}")
    print(f"      Max difference: ${abs_difference.max():.2f}")
    print(f"      Std deviation: ${abs_difference.std():.2f}")
    
    # Check percentage difference
    pct_diff = (abs_difference / df["total_amount"] * 100).mean()
    print(f"      Average % difference: {pct_diff:.2f}%")
    
    if pct_diff < 1:
        print(f"    ✓ Data is consistent (differences < 1%)")
    else:
        print(f"    ⚠️  Warning: Differences detected - check source data")

print(f"\n✓ Feature engineering complete")

# ========== STEP 10: SUMMARY STATISTICS ==========
print("\n" + "=" * 80)
print("STEP 10: CLEANED DATA SUMMARY")
print("=" * 80)

print(f"\nDataset Dimensions:")
print(f"  Total rows: {df.shape[0]:,}")
print(f"  Total columns: {df.shape[1]}")

print(f"\nColumn Names:")
print(f"  {df.columns.tolist()}")

print(f"\nData Types:")
print(df.dtypes)

print(f"\nBasic Statistics:")
print(df.describe(include='all'))

print(f"\nCategorical Column Values:")
categorical_cols = df.select_dtypes(include=['object']).columns
for col in categorical_cols:
    if col not in ["month_name", "day_of_week"]:  # Skip datetime-derived text
        unique_count = df[col].nunique()
        print(f"\n  {col}: {unique_count} unique values")
        if unique_count <= 20:
            print(f"    Values: {df[col].unique().tolist()}")
        else:
            print(f"    Top 10: {df[col].value_counts().head(10).to_dict()}")

# ========== STEP 11: FINAL DATA QUALITY REPORT ==========
print("\n" + "=" * 80)
print("STEP 11: DATA QUALITY REPORT")
print("=" * 80)

print(f"\nData Completeness:")
completeness = (1 - df.isnull().sum().sum() / (df.shape[0] * df.shape[1])) * 100
print(f"  Overall completeness: {completeness:.2f}%")

print(f"\nData Types:")
print(f"  Numeric columns: {df.select_dtypes(include=[np.number]).shape[1]}")
print(f"  Text columns: {df.select_dtypes(include=['object']).shape[1]}")
print(f"  Date columns: {df.select_dtypes(include=['datetime64']).shape[1]}")

print(f"\nValue Ranges:")
if "age" in df.columns:
    print(f"  Age: {df['age'].min():.0f} to {df['age'].max():.0f}")
if "quantity" in df.columns:
    print(f"  Quantity: {df['quantity'].min():.0f} to {df['quantity'].max():.0f}")
if "price_per_unit" in df.columns:
    print(f"  Price: ${df['price_per_unit'].min():.2f} to ${df['price_per_unit'].max():.2f}")
if "total_amount" in df.columns:
    print(f"  Total Amount: ${df['total_amount'].min():.2f} to ${df['total_amount'].max():.2f}")

# ========== STEP 12: DISPLAY SAMPLE DATA ==========
print("\n" + "=" * 80)
print("STEP 12: SAMPLE OF CLEANED DATA (First 10 rows)")
print("=" * 80)
print(df.head(10).to_string())

print("\n" + "=" * 80)
print("SAMPLE OF CLEANED DATA (Last 5 rows)")
print("=" * 80)
print(df.tail(5).to_string())

# ========== STEP 13: SAVE CLEANED DATA ==========
print("\n" + "=" * 80)
print("STEP 13: SAVING CLEANED DATA")
print("=" * 80)

clean_path = "retail_sales_clean.csv"
df.to_csv(clean_path, index=False)

print(f"\n✓ Cleaned data successfully saved!")
print(f"  Filename: {clean_path}")
print(f"  Location: {pd.os.path.abspath(clean_path)}")
print(f"  Total records: {len(df):,}")
print(f"  Total columns: {df.shape[1]}")

if "date" in df.columns:
    print(f"  Date range: {df['date'].min().date()} to {df['date'].max().date()}")
    days_span = (df['date'].max() - df['date'].min()).days
    print(f"  Time span: {days_span} days")