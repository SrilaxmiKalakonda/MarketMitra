from flask import Flask, render_template, request
from preprocessing.preprocess import load_data
from models.predictor import predict_prices
from ui.insights import get_insights

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        commodity = request.form["commodity"]
        state = request.form["state"]

        filepath = f"data/{state}/{state}_{commodity.replace(' ', '')}_Prices.xlsx"

        df = load_data(filepath)

        present, m1, m2, m3, trend = predict_prices(df)
        farmer, consumer, reseller = get_insights(trend)

        hist_prices = df.tail(6)["Price"].tolist()
        hist_labels = df.tail(6)["Date"].dt.strftime("%b %Y").tolist()

        chart_labels = hist_labels + ["After 1 Month", "After 2 Months", "After 3 Months"]
        chart_prices = hist_prices + [m1, m2, m3]

        return render_template(
            "result.html",
            commodity=commodity,
            state=state,
            present=present,
            m1=m1,
            m2=m2,
            m3=m3,
            trend=trend,
            farmer=farmer,
            consumer=consumer,
            reseller=reseller,
            chart_labels=chart_labels,
            chart_prices=chart_prices
        )

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
