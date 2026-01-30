import numpy as np

def predict_prices(df):
    prices = df["Price"].values
    present = prices[-1]

    avg_change = np.mean(np.diff(prices)) if len(prices) > 1 else 0

    after_1 = present + avg_change
    after_2 = after_1 + avg_change
    after_3 = after_2 + avg_change

    if after_3 > present:
        trend = "Increasing"
    elif after_3 < present:
        trend = "Decreasing"
    else:
        trend = "Stable"

    return round(present), round(after_1), round(after_2), round(after_3), trend
