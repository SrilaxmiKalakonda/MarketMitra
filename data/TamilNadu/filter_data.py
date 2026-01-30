import pandas as pd

# Load original file
df = pd.read_excel("TamilNadu_Paddy_Prices.xlsx")

# Filter for Telangana + Tomato
filtered_df = df[
    (df["state"] == "Tamil Nadu") &
    (df["commodity"] == "Paddy(Dhan)(Common)")
]

# Save filtered data (overwrite or new file)
filtered_df.to_excel("TamilNadu_Paddy_Prices.xlsx", index=False)

print("Filtering done successfully!")
print("States:", filtered_df["state"].unique())
print("Commodities:", filtered_df["commodity"].unique())
