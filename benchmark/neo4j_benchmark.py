import os
import time
from statistics import median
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

WARMUP = 10
ITERATIONS = 100


def percentile(data, p):
    data = sorted(data)
    index = int((p / 100) * len(data))
    index = min(index, len(data) - 1)
    return data[index]


def benchmark(query, name, **params):

    timings = []

    with driver.session(database=DATABASE) as session:

        for _ in range(WARMUP):
            session.run(query, **params).consume()

        for _ in range(ITERATIONS):
            start = time.perf_counter()
            session.run(query, **params).consume()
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
    "MATCH (u:User {id:$id}) RETURN u",
    "Point Lookup",
    id="30"
)

benchmark(
    """
    MATCH (u:User {id:$id})-[:VOTED]->(n)
    RETURN count(n)
    """,
    "1-Hop Traversal",
    id="30"
)

benchmark(
    """
    MATCH (u:User {id:$id})
    -[:VOTED]->()
    -[:VOTED]->(n)
    RETURN count(n)
    """,
    "2-Hop Traversal",
    id="30"
)

benchmark(
    """
    MATCH (u:User {id:$id})
    -[:VOTED]->()
    -[:VOTED]->()
    -[:VOTED]->(n)
    RETURN count(n)
    """,
    "3-Hop Traversal",
    id="30"
)

benchmark(
    """
    MATCH (u:User)
    WHERE u.id=$id
    RETURN u
    """,
    "Indexed Lookup",
    id="30"
)

benchmark(
    """
    MATCH (u:User)-[:VOTED]->()
    RETURN count(u)
    """,
    "Aggregation"
)

driver.close()