import pandas as pd

# Step 1: Load dataset
df = pd.read_csv("data/Traffic_Violations.csv", low_memory=False)

# Step 2: Show basic information
print("Shape of dataset:", df.shape)
print("Columns:", df.columns)
print("Missing values:\n", df.isnull().sum())

# Step 3: Convert Date column to proper format
df["Date Of Stop"] = pd.to_datetime(df["Date Of Stop"], errors="coerce")

# Step 4: Fill missing text values
text_columns = df.select_dtypes(include="object").columns
df[text_columns] = df[text_columns].fillna("Unknown")

# Step 5: Remove invalid coordinates (0,0)
if "Latitude" in df.columns and "Longitude" in df.columns:
    df = df[(df["Latitude"] != 0) & (df["Longitude"] != 0)]

# Step 6: Remove duplicates using SeqID
if "SeqID" in df.columns:
    df = df.drop_duplicates(subset="SeqID")

# Step 7: Save cleaned data
df.to_csv("data/cleaned_traffic_violations.csv", index=False)

print("✅ Data Cleaning Completed")
print("Cleaned Shape:", df.shape)