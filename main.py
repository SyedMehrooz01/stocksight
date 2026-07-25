from flask import Flask, jsonify

app = Flask(__name__)

stocks = [
    {"symbol": "AAPL", "price": 189.42, "change": 1.24},
    {"symbol": "TSLA", "price": 245.30, "change": -2.11},
    {"symbol": "NVDA", "price": 875.40, "change": 3.21},
]

@app.route("/stocks", methods=["GET"])
def get_stocks():
    return jsonify(stocks)

@app.route("/stocks/<symbol>", methods=["GET"])
def get_stock(symbol):
    for stock in stocks:
        if stock["symbol"] == symbol.upper():
            return jsonify(stock)
    return jsonify({"error": "Stock not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)