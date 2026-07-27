# StockSight

A Flask-based stock predictor app with a simple frontend and backend API.

## Features

- Flask API for stock data and watchlist/portfolio management
- PostgreSQL database for watchlist and portfolio storage
- Bootstrap-like UI built with HTML/CSS and JavaScript
- Example endpoints:
  - `GET /stocks`
  - `GET /watchlist`
  - `POST /watchlist`
  - `GET /portfolio`

## Setup

1. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Create the PostgreSQL database and tables:
   ```bash
   python database.py
   ```

3. Update `server.py` with your PostgreSQL password if needed.

4. Run the app:
   ```bash
   python server.py
   ```

5. Open your browser at `http://127.0.0.1:5000/`.

## GitHub

Repo: https://github.com/SyedMehrooz01/stocksight
