import pandas as pd

# Load original file
df = pd.read_excel("AndhraPradesh_GreenChilli_Prices.xlsx")

# Filter for Telangana + Tomato
filtered_df = df[
    (df["state"] == "Andhra Pradesh") &
    (df["commodity"] == "Green Chilli")
]

# Save filtered data (overwrite or new file)
filtered_df.to_excel("AndhraPradesh_GreenChilli_Prices.xlsx", index=False)

print("Filtering done successfully!")
print("States:", filtered_df["state"].unique())
print("Commodities:", filtered_df["commodity"].unique())
