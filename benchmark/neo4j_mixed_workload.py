import os
import time
import random
from concurrent.futures import ThreadPoolExecutor
from dotenv import load_dotenv
from neo4j import GraphDatabase

load_dotenv()

driver = GraphDatabase.driver(
    os.getenv("NEO4J_URI"),
    auth=(
        os.getenv("NEO4J_USERNAME"),
        os.getenv("NEO4J_PASSWORD")
    )
)

DATABASE = os.getenv("NEO4J_DATABASE")

CONCURRENCY = 10
QUERIES_PER_THREAD = 100


def worker():
    with driver.session(database=DATABASE) as session:
        for _ in range(QUERIES_PER_THREAD):

            user = str(random.randint(1, 7000))

            if random.random() < 0.8:
                session.run(
                    """
                    MATCH (u:User {id:$id})
                    RETURN u
                    """,
                    id=user
                ).consume()
            else:
                target = str(random.randint(1, 7000))
                session.run(
                    """
                    MERGE (a:User {id:$id1})
                    MERGE (b:User {id:$id2})
                    MERGE (a)-[:VOTED]->(b)
                    """,
                    id1=user,
                    id2=target,
                ).consume()


start = time.perf_counter()

with ThreadPoolExecutor(max_workers=CONCURRENCY) as executor:
    futures = [executor.submit(worker) for _ in range(CONCURRENCY)]

    for future in futures:
        future.result()

end = time.perf_counter()

total_queries = CONCURRENCY * QUERIES_PER_THREAD
elapsed = end - start

print("=" * 50)
print("Mixed Workload Benchmark")
print(f"Concurrency     : {CONCURRENCY}")
print(f"Total Queries   : {total_queries}")
print(f"Elapsed Time    : {elapsed:.2f} sec")
print(f"Throughput      : {total_queries/elapsed:.2f} queries/sec")

driver.close()