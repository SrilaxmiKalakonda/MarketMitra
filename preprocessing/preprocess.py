import pandas as pd

def load_data(filepath):
    df = pd.read_excel(filepath)

    # Clean column names
    df.columns = df.columns.str.strip().str.replace(" ", "_")

    # ---- HANDLE DATE COLUMN SAFELY ----
    date_col = None
    for col in df.columns:
        if "date" in col.lower():
            date_col = col
            break

    if date_col is None:
        raise ValueError("No date column found in dataset")

    df["Date"] = pd.to_datetime(df[date_col])

    # Sort by date
    df = df.sort_values("Date")

    # ---- HANDLE MODAL PRICE COLUMN ----
    price_col = None
    for col in df.columns:
        if "modal" in col.lower():
            price_col = col
            break

    if price_col is None:
        raise ValueError("No modal price column found in dataset")

    df = df[["Date", price_col]]
    df.rename(columns={price_col: "Price"}, inplace=True)

    return df
