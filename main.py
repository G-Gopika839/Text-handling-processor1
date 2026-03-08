import time
from loader import load_file
from rule_engine import analyze_text
from database import create_table, insert_bulk
from concurrent.futures import ThreadPoolExecutor
from multiprocessing import Pool


def process_review(review):
    return analyze_text([review])


if __name__ == "__main__":

    # 1️⃣ Load Reviews
    reviews = load_file("bigdata.txt")

    # 2️⃣ Ensure Minimum 100 Reviews
    if len(reviews) < 100:
       # reviews = reviews * (100 // len(reviews) + 1)

    #reviews = reviews[:100] 
        #reviews = reviews * (10000 // len(reviews) + 1)
        #test_reviews = test_reviews[:10000]# exactly 100
        test_reviews = reviews * (100000 // len(reviews) + 1)
        test_reviews = test_reviews[:100000]

    create_table()

    # 
    # SINGLE PROCESSING
    # 
    start = time.perf_counter()

    single_results = []
    for review in reviews:
        single_results.append(process_review(review))

    single_time = time.time() - start
    print("Single Processing Time:", single_time)

    # Store results (only once to DB)
    insert_bulk(single_results)

    # 
    #  THREADING
    # 
    start = time.perf_counter()

    with ThreadPoolExecutor() as executor:
        thread_results = list(executor.map(process_review, reviews))

    thread_time = time.time() - start
    print("Threading Time:", thread_time)

    # 
    #  MULTIPROCESSING
    # 
    start = time.perf_counter()

    with Pool() as pool:
        mp_results = pool.map(process_review, reviews)

    mp_time = time.time() - start
    print("Multiprocessing Time:", mp_time)