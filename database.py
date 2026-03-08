import sqlite3


# create database and table
def create_table():

    conn = sqlite3.connect("results.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS reviews (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        review_text TEXT,
        sentiment TEXT,
        score INTEGER
    )
    """)

    conn.commit()
    conn.close()


# create index for faster query
def create_index():

    conn = sqlite3.connect("results.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE INDEX IF NOT EXISTS idx_sentiment
    ON reviews(sentiment)
    """)

    conn.commit()
    conn.close()

    print("Database index created for faster queries")


# insert multiple records
def insert_reviews(results):

    conn = sqlite3.connect("results.db")
    cursor = conn.cursor()

    cursor.executemany(
        "INSERT INTO reviews (review_text, sentiment, score) VALUES (?, ?, ?)",
        results
    )

    conn.commit()
    conn.close()


# view all records
def fetch_all():

    conn = sqlite3.connect("results.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM reviews")

    rows = cursor.fetchall()

    conn.close()

    return rows


# sentiment distribution query
def sentiment_distribution():

    conn = sqlite3.connect("results.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT sentiment, COUNT(*) 
    FROM reviews
    GROUP BY sentiment
    """)

    rows = cursor.fetchall()

    conn.close()

    print("\nSentiment Distribution (From Database)")
    print("--------------------------------------")

    for sentiment, count in rows:
        print(sentiment, ":", count)