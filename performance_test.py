import time
import sqlite3
from concurrent.futures import ThreadPoolExecutor
from multiprocessing import Pool

from loader import load_file
from rule_engine import analyze_text
from database import create_table, create_index, insert_reviews


# Sequential Processing
def sequential_processing(reviews):

    results = []

    for review in reviews:
        review,sentiment, score = analyze_text(review)
        results.append((review, sentiment, score))

    return results


# Thread Processing
def thread_processing(reviews):

    results = []

    with ThreadPoolExecutor(max_workers=8) as executor:

        output = executor.map(analyze_text, reviews)

        for review, sentiment, score in output:
            results.append((review, sentiment, score))

    return results


# Multiprocessing
def process_review(review):

    review, sentiment, score = analyze_text(review)

    return (review, sentiment, score)


def multiprocessing_processing(reviews):
    start = time.time()


    with Pool() as pool:
        results = pool.map(process_review, reviews)
    end = time.time()
    


    return results


# Insert into database and measure time
def insert_into_db(results):

    start = time.time()

    insert_reviews(results)

    end = time.time()

    return end - start


# Query time measurement
def query_time():

    conn = sqlite3.connect("results.db")
    cursor = conn.cursor()

    start = time.time()

    cursor.execute("SELECT * FROM reviews WHERE sentiment='Positive'")
    cursor.fetchall()

    end = time.time()

    conn.close()

    return end - start


# Sentiment distribution
def sentiment_distribution(results):

    positive = 0
    negative = 0
    neutral = 0

    for r in results:

        sentiment = r[1]

        if sentiment == "Positive":
            positive += 1
        elif sentiment == "Negative":
            negative += 1
        else:
            neutral += 1

    total = positive + negative + neutral

    print("\nSentiment Distribution")
    print("----------------------")
    print("Positive:", positive)
    print("Negative:", negative)
    print("Neutral :", neutral)


# Run performance test
def run_test(size):

    print("\nTesting with", size, "reviews")

    reviews = load_file("bigdata.txt")[:size]

    create_table()
    create_index()

    # Sequential
    start = time.time()
    results = sequential_processing(reviews)
    end = time.time()

    print("Sequential processing:", round(end - start,6))

    insert_time = insert_into_db(results)
    print("Insert time:", insert_time)

    q_time = query_time()
    print("Query time:", q_time)

    sentiment_distribution(results)

    # Threading
    start = time.time()
    thread_processing(reviews)
    end = time.time()

    print("Threading time:", end - start)

    # Multiprocessing
    start = time.time()
    multiprocessing_processing(reviews)
    end = time.time()

    print("Multiprocessing time:", end - start)


# Main execution
if __name__ == "__main__":

    run_test(100)
    run_test(10000)
    run_test(100000)