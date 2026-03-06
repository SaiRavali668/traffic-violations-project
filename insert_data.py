import pandas as pd
from db_connection import create_connection

# Load cleaned dataset
df = pd.read_csv("data/cleaned_traffic_violations.csv", low_memory=False)

# Select only required columns
df = df[[
    "SeqID", "Date Of Stop", "Time Of Stop", "Description",
    "Location", "Latitude", "Longitude",
    "VehicleType", "Make", "Model", "Color",
    "Violation Type", "Charge", "Race", "Gender"
]]

# Rename columns to match SQL table
df.columns = [
    "seqid", "date_of_stop", "time_of_stop", "description",
    "location", "latitude", "longitude",
    "vehicle_type", "make", "model", "color",
    "violation_type", "charge", "race", "gender"
]

# Create connection
conn = create_connection()
cursor = conn.cursor()

# Insert data into table
for _, row in df.iterrows():
    cursor.execute("""
        INSERT INTO traffic_violations VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        ON CONFLICT (seqid) DO NOTHING;
    """, tuple(row))

conn.commit()
cursor.close()
conn.close()

print("✅ Data inserted into PostgreSQL successfully!")