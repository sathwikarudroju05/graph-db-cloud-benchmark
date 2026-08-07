import os
import random
import time
from concurrent.futures import ThreadPoolExecutor

from dotenv import load_dotenv
from neo4j import GraphDatabase

load_dotenv()

driver = GraphDatabase.driver(
    os.getenv("COGNODB_URI"),
    auth=(
        os.getenv("COGNODB_USERNAME"),
        os.getenv("COGNODB_PASSWORD")
    )
)

TOTAL_QUERIES = 1000
CONCURRENCY = 10


def worker():
    with driver.session() as session:

        user_id = str(random.randint(1, 100))

        if random.random() < 0.8:
            session.run(
                """
                MATCH (u:User {id:$id})-[:VOTED]->(n)
                RETURN count(n)
                """,
                id=user_id,
            ).consume()

        else:
            session.run(
                """
                MERGE (a:User {id:$id})
                MERGE (b:User {id:'0'})
                MERGE (a)-[:VOTED]->(b)
                """,
                id=user_id,
            ).consume()


start = time.perf_counter()

with ThreadPoolExecutor(max_workers=CONCURRENCY) as executor:
    futures = [executor.submit(worker) for _ in range(TOTAL_QUERIES)]

    for future in futures:
        future.result()

end = time.perf_counter()

elapsed = end - start

print("=" * 50)
print("Mixed Workload Benchmark")
print(f"Concurrency     : {CONCURRENCY}")
print(f"Total Queries   : {TOTAL_QUERIES}")
print(f"Elapsed Time    : {elapsed:.2f} sec")
print(f"Throughput      : {TOTAL_QUERIES / elapsed:.2f} queries/sec")

driver.close()