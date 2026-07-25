import yfinance as yf

print("fetching AAPL...")

stock = yf.Ticker("AAPL")
history = stock.history(period="5d")

print(history)