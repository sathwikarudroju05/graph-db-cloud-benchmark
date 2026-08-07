import os
import random
import time
from concurrent.futures import ThreadPoolExecutor
from dotenv import load_dotenv
from falkordb import FalkorDB

load_dotenv()

db = FalkorDB(
    host=os.getenv("FALKORDB_HOST"),
    port=int(os.getenv("FALKORDB_PORT")),
    username=os.getenv("FALKORDB_USERNAME"),
    password=os.getenv("FALKORDB_PASSWORD"),
)

graph = db.select_graph(os.getenv("FALKORDB_GRAPH"))

CONCURRENCY = 10
QUERIES_PER_THREAD = 100


def worker():

    for _ in range(QUERIES_PER_THREAD):

        node = random.randint(1, 7000)

        if random.random() < 0.8:

            graph.query(
                f"""
                MATCH (u:User {{id:'{node}'}})
                RETURN u
                """
            )

        else:

            target = random.randint(1, 7000)

            graph.query(
                f"""
                MERGE (a:User {{id:'{node}'}})
                MERGE (b:User {{id:'{target}'}})
                MERGE (a)-[:VOTED]->(b)
                """
            )


start = time.perf_counter()

with ThreadPoolExecutor(max_workers=CONCURRENCY) as executor:
    executor.map(lambda _: worker(), range(CONCURRENCY))

end = time.perf_counter()

elapsed = end - start

total_queries = CONCURRENCY * QUERIES_PER_THREAD

print("=" * 50)
print("Mixed Workload Benchmark")
print(f"Concurrency     : {CONCURRENCY}")
print(f"Total Queries   : {total_queries}")
print(f"Elapsed Time    : {elapsed:.2f} sec")
print(f"Throughput      : {total_queries/elapsed:.2f} queries/sec")