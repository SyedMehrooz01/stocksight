from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
from model import predict_stock
import yfinance as yf
import psycopg2
import os

app = Flask(__name__)
CORS(app)

# ── SERVE FRONTEND ──────────────────────────────

@app.route("/")
def index():
    return send_from_directory(os.path.abspath(os.path.dirname(__file__)), "index.html")

@app.route('/<path:filename>')
def serve_file(filename):
    if '.' in filename:
        root = os.path.abspath(os.path.dirname(__file__))
        if os.path.exists(os.path.join(root, filename)):
            return send_from_directory(root, filename)
    return jsonify({"error": "Not Found"}), 404

# ── DATABASE ──────────────────────────────

def get_db():
    return psycopg2.connect(
        host="localhost",
        port=5432,
        database="stocksight",
        user="postgres",
        password="5599"
    )

# ── STOCK ROUTES ──────────────────────────────

def get_stock_data(symbol):
    stock = yf.Ticker(symbol)
    info = stock.info
    return {
        "symbol": symbol,
        "name": info.get("longName", symbol),
        "price": info.get("currentPrice", 0),
        "change": round(info.get("regularMarketChangePercent", 0), 2),
        "volume": info.get("volume", 0),
        "market_cap": info.get("marketCap", 0),
        "high_52w": info.get("fiftyTwoWeekHigh", 0),
        "low_52w": info.get("fiftyTwoWeekLow", 0),
    }

@app.route("/stocks", methods=["GET"])
def get_stocks():
    symbols = ["AAPL", "TSLA", "NVDA", "MSFT", "GOOGL"]
    results = []
    for symbol in symbols:
        try:
            results.append(get_stock_data(symbol))
        except:
            pass
    return jsonify(results)

@app.route("/stocks/<symbol>", methods=["GET"])
def get_stock(symbol):
    try:
        return jsonify(get_stock_data(symbol.upper()))
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ── PREDICT ROUTE ──────────────────────────────

@app.route("/predict/<symbol>", methods=["GET"])
def predict(symbol):
    try:
        result = predict_stock(symbol.upper())
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ── WATCHLIST ROUTES ──────────────────────────────

@app.route("/watchlist", methods=["GET"])
def get_watchlist():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT id, symbol, added_at FROM watchlist")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify([
        {"id": r[0], "symbol": r[1], "added_at": str(r[2])}
        for r in rows
    ])

@app.route("/watchlist", methods=["POST"])
def add_to_watchlist():
    data = request.get_json()
    symbol = data["symbol"].upper()
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO watchlist (symbol) VALUES (%s) RETURNING id",
        (symbol,)
    )
    new_id = cursor.fetchone()[0]
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"id": new_id, "symbol": symbol}), 201

@app.route("/watchlist/<int:id>", methods=["DELETE"])
def remove_from_watchlist(id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM watchlist WHERE id = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"deleted": True})

# ── PORTFOLIO ROUTES ──────────────────────────────

@app.route("/portfolio", methods=["GET"])
def get_portfolio():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT id, symbol, shares, buy_price, bought_at FROM portfolio")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify([
        {"id": r[0], "symbol": r[1], "shares": float(r[2]), "buy_price": float(r[3]), "bought_at": str(r[4])}
        for r in rows
    ])

@app.route("/portfolio", methods=["POST"])
def add_to_portfolio():
    data = request.get_json()
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO portfolio (symbol, shares, buy_price) VALUES (%s, %s, %s) RETURNING id",
        (data["symbol"].upper(), data["shares"], data["buy_price"])
    )
    new_id = cursor.fetchone()[0]
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"id": new_id, **data}), 201

# ── THIS IS ALWAYS LAST ──────────────────────────────

if __name__ == "__main__":
    app.run(debug=True)
# ── PAKISTAN STOCK EXCHANGE ROUTES ──────────────────────────────

PSX_STOCKS = [
    {"symbol": "OGDC.KA", "name": "Oil & Gas Development Co."},
    {"symbol": "HBL.KA",  "name": "Habib Bank Limited"},
    {"symbol": "LUCK.KA", "name": "Lucky Cement"},
    {"symbol": "PSO.KA",  "name": "Pakistan State Oil"},
    {"symbol": "ENGRO.KA","name": "Engro Corporation"},
    {"symbol": "UBL.KA",  "name": "United Bank Limited"},
    {"symbol": "MCB.KA",  "name": "MCB Bank Limited"},
    {"symbol": "HUBC.KA", "name": "Hub Power Company"},
    {"symbol": "MARI.KA", "name": "Mari Petroleum"},
    {"symbol": "TRG.KA",  "name": "TRG Pakistan"},
]

@app.route("/psx", methods=["GET"])
def get_psx_stocks():
    results = []
    for stock in PSX_STOCKS:
        try:
            ticker = yf.Ticker(stock["symbol"])
            info = ticker.info
            results.append({
                "symbol": stock["symbol"].replace(".KA", ""),
                "name": stock["name"],
                "price": info.get("currentPrice", 0),
                "change": round(info.get("regularMarketChangePercent", 0), 2),
                "volume": info.get("volume", 0),
                "high_52w": info.get("fiftyTwoWeekHigh", 0),
                "low_52w": info.get("fiftyTwoWeekLow", 0),
            })
        except:
            pass
    return jsonify(results)

@app.route("/psx/<symbol>", methods=["GET"])
def get_psx_stock(symbol):
    try:
        ticker = yf.Ticker(symbol.upper() + ".KA")
        info = ticker.info
        return jsonify({
            "symbol": symbol.upper(),
            "name": info.get("longName", symbol),
            "price": info.get("currentPrice", 0),
            "change": round(info.get("regularMarketChangePercent", 0), 2),
            "volume": info.get("volume", 0),
            "market_cap": info.get("marketCap", 0),
            "high_52w": info.get("fiftyTwoWeekHigh", 0),
            "low_52w": info.get("fiftyTwoWeekLow", 0),
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/predict/psx/<symbol>", methods=["GET"])
def predict_psx(symbol):
    try:
        result = predict_stock(symbol.upper() + ".KA")
        result["symbol"] = symbol.upper()
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500