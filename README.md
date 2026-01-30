🌾 MarketMitra

Smart Price Forecasting & Decision Support System

📌 Project Overview

MarketMitra is a web-based application designed to help farmers, consumers, and resellers make informed decisions by predicting future prices of essential agricultural commodities.

The system allows users to:

Select a commodity

Select a state

View current price, future price predictions, price trend charts, and stakeholder perspectives

🎯 Objectives

Predict short-term commodity prices (1–3 months)

Visualize price trends using charts

Provide decision support for:

👨‍🌾 Farmers

🧺 Consumers

🏪 Resellers

Build an easy-to-use web interface

🌍 Supported States

Telangana

AndhraPradesh

Maharashtra

TamilNadu

Karnataka

🌾 Supported Commodities

Cotton

Tomato

Paddy

Potato

Onion

Green Chilli

Tamarind

🗂 Dataset Description

Commodity price datasets are collected and filtered state-wise and commodity-wise

Each dataset contains:

Date / Arrival Date

Modal Price (₹/quintal)

📁 Dataset Structure
data/
├── Telangana/
│   ├── Telangana_Tomato_Prices.xlsx
│   ├── Telangana_Onion_Prices.xlsx
│   └── ...
├── AndhraPradesh/
├── Maharashtra/
├── TamilNadu/
└── Karnataka/

🧠 Methodology

Data Loading

Load Excel dataset based on user selection

Data Preprocessing

Clean column names

Automatically detect date and price columns

Sort data chronologically

Price Forecasting

Use simple trend-based prediction

Forecast prices for:

After 1 month

After 2 months

After 3 months

Trend Analysis

Identify trend as:

Increasing 📈

Decreasing 📉

Stable ➖

Visualization

Line chart for historical + predicted prices

Decision Support

Generate insights for:

Farmer

Consumer

Reseller

🖥️ System Architecture
User Interface (HTML + CSS)
        |
        v
Flask Backend (Python)
        |
        v
Data Preprocessing (Pandas)
        |
        v
Prediction & Visualization (Chart.js)

🧑‍💻 Technologies Used

Frontend

HTML

CSS

JavaScript

Chart.js

Backend

Python

Flask

Data Processing

Pandas

NumPy

📊 Output Features

Present Price (₹/quintal)

Price after 1, 2, and 3 months

Trend indicator (Increasing / Decreasing / Stable)

Line chart showing price movement

Perspectives:

👨‍🌾 Farmer Perspective

🧺 Consumer Perspective

🏪 Reseller Perspective

▶️ How to Run the Project
1️⃣ Install Required Libraries
pip install flask pandas openpyxl

2️⃣ Run the Application
python app.py

3️⃣ Open in Browser
http://127.0.0.1:5000

🧪 Sample Use Case

Commodity: Potato

State: AndhraPradesh

Output:

Current price

Future price prediction

Price trend chart

Actionable insights for stakeholders

🚀 Future Enhancements

Use Machine Learning models (ARIMA, LSTM)

Add weather and inflation data

Add district-level predictions

User login system

Mobile-friendly UI

Download reports as PDF

📝 Conclusion

MarketMitra demonstrates how data analytics and web technologies can be applied to solve real-world agricultural pricing problems.
The project provides practical decision support and can be extended into a full-scale intelligent forecasting system.