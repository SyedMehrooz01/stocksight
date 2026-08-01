import yfinance as yf
import numpy as np
from sklearn.linear_model import LinearRegression

def predict_stock(symbol, days=7):
    # get 6 months of historical data
    stock = yf.Ticker(symbol)
    history = stock.history(period="6mo")

    # get closing prices
    prices = history["Close"].values

    # prepare data for the model
    # X = day numbers (0, 1, 2, 3...)
    # y = prices on those days
    X = np.array(range(len(prices))).reshape(-1, 1)
    y = prices

    # train the model
    model = LinearRegression()
    model.fit(X, y)

    # predict next 7 days
    last_day = len(prices)
    future_days = np.array(range(last_day, last_day + days)).reshape(-1, 1)
    predictions = model.predict(future_days)

    # build result
    current_price = prices[-1]
    result = {
        "symbol": symbol,
        "current_price": round(float(current_price), 2),
        "predictions": []
    }

    for i, pred in enumerate(predictions):
        result["predictions"].append({
            "day": i + 1,
            "predicted_price": round(float(pred), 2),
            "change_pct": round(((float(pred) - current_price) / current_price) * 100, 2)
        })

    return result


# test it
if __name__ == "__main__":
    result = predict_stock("AAPL")
    print(f"Current price: ${result['current_price']}")
    print("\n7-day prediction:")
    for p in result["predictions"]:
        direction = "▲" if p["change_pct"] >= 0 else "▼"
        print(f"Day {p['day']}: ${p['predicted_price']} {direction} {p['change_pct']}%")