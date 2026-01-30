def get_insights(trend):
    if trend == "Increasing":
        farmer = [
            "Prices are expected to increase",
            "Store commodity for 2–3 weeks",
            "Selling later may give higher profit"
        ]
        consumer = [
            "Prices may rise soon",
            "Buy early or reduce usage"
        ]
        reseller = [
            "Moderate stocking recommended",
            "Avoid over-stocking due to perishability"
        ]
    elif trend == "Decreasing":
        farmer = ["Sell early to avoid losses"]
        consumer = ["Good time to buy"]
        reseller = ["Avoid long-term storage"]
    else:
        farmer = ["Stable prices expected"]
        consumer = ["No major price change expected"]
        reseller = ["Maintain normal inventory"]

    return farmer, consumer, reseller
