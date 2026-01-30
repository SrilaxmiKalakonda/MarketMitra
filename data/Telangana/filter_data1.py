import pandas as pd

df = pd.read_excel("Telangana_Paddy_Prices.xlsx")

filtered_df = df[
    (df["State"].str.strip() == "Telangana") &
    (df["Commodity"].str.contains("Paddy", case=False, na=False))
]

filtered_df.to_excel("Telangana_Paddy_Prices.xlsx", index=False)

print("Filtering done successfully!")
print("States:", filtered_df["State"].unique())
print("Commodities:", filtered_df["Commodity"].unique())
