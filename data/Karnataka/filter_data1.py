import pandas as pd

# Load original file
df = pd.read_excel("Karnataka_Tomato_Prices.xlsx")

# Filter for Telangana + Tomato
filtered_df = df[
    (df["state"] == "Karnataka") &
    (df["commodity"] == "Tomato")
]

# Save filtered data (overwrite or new file)
filtered_df.to_excel("Karnataka_Tomato_Prices.xlsx", index=False)

print("Filtering done successfully!")
print("States:", filtered_df["state"].unique())
print("Commodities:", filtered_df["commodity"].unique())
