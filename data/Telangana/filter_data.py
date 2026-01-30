import pandas as pd

# Load original file
df = pd.read_excel("Telangana_GreenChilli_Price.xlsx")

# Filter for Telangana + Tomato
filtered_df = df[
    (df["State"] == "Telangana") &
    (df["Commodity"] == "Green Chilli")
]

# Save filtered data (overwrite or new file)
filtered_df.to_excel("Telangana_GreenChilli_Price.xlsx", index=False)

print("Filtering done successfully!")
print("States:", filtered_df["State"].unique())
print("Commodities:", filtered_df["Commodity"].unique())
