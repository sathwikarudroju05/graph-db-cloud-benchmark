import os
import time
from statistics import median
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

WARMUP = 10
ITERATIONS = 100


def percentile(data, p):
    data = sorted(data)
    index = int((p / 100) * len(data))
    index = min(index, len(data) - 1)
    return data[index]


def benchmark(query, name):

    for _ in range(WARMUP):
        graph.query(query)

    timings = []

    for _ in range(ITERATIONS):

        start = time.perf_counter()

        graph.query(query)

        end = time.perf_counter()

        timings.append((end - start) * 1000)

    print("=" * 50)
    print(name)
    print(f"Iterations : {ITERATIONS}")
    print(f"Median (p50): {median(timings):.2f} ms")
    print(f"p95        : {percentile(timings,95):.2f} ms")
    print(f"Min        : {min(timings):.2f} ms")
    print(f"Max        : {max(timings):.2f} ms")


benchmark(
    "MATCH (n:User) RETURN count(n)",
    "Count Users"
)

benchmark(
    "MATCH ()-[r:VOTED]->() RETURN count(r)",
    "Count Relationships"
)

benchmark(
    "MATCH (n:User {id:'30'}) RETURN n",
    "Point Lookup"
)

benchmark(
    """
    MATCH (n:User {id:'30'})-[:VOTED]->(m)
    RETURN count(m)
    """,
    "1-Hop Traversal"
)

benchmark(
    """
    MATCH (n:User {id:'30'})-[:VOTED]->()-[:VOTED]->(m)
    RETURN count(m)
    """,
    "2-Hop Traversal"
)

benchmark(
    """
    MATCH (n:User {id:'30'})
          -[:VOTED]->()
          -[:VOTED]->()
          -[:VOTED]->(m)
    RETURN count(m)
    """,
    "3-Hop Traversal"
)

benchmark(
    """
    MATCH (u:User)
    WHERE u.id='30'
    RETURN u
    """,
    "Indexed Lookup"
)

benchmark(
    """
    MATCH (u:User)-[:VOTED]->()
    RETURN count(u)
    """,
    "Aggregation"
)