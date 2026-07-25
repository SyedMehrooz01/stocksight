import psycopg2

# connect to your database
conn = psycopg2.connect(
    host="localhost",
    port=5432,
    database="stocksight",
    user="postgres",
    password="5599"   # replace with your password
)

cursor = conn.cursor()

# create a watchlist table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS watchlist (
        id SERIAL PRIMARY KEY,
        symbol VARCHAR(10) NOT NULL,
        added_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
""")

# create a portfolio table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS portfolio (
        id SERIAL PRIMARY KEY,
        symbol VARCHAR(10) NOT NULL,
        shares DECIMAL NOT NULL,
        buy_price DECIMAL NOT NULL,
        bought_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
""")

conn.commit()
print("Tables created successfully!")
cursor.close()
conn.close()