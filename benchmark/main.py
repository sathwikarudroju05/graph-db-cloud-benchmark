import os
import time
from statistics import median
from dotenv import load_dotenv
from neo4j import GraphDatabase

load_dotenv()

URI = os.getenv("COGNODB_URI")
USERNAME = os.getenv("COGNODB_USERNAME")
PASSWORD = os.getenv("COGNODB_PASSWORD")

driver = GraphDatabase.driver(
    URI,
    auth=(USERNAME, PASSWORD)
)

WARMUP = 10
ITERATIONS = 100


def percentile(data, p):
    data = sorted(data)
    index = int((p / 100) * len(data))
    index = min(index, len(data) - 1)
    return data[index]


def benchmark(query, name, **params):

    with driver.session() as session:

        # Warm-up
        for _ in range(WARMUP):
            session.run(query, **params).consume()

        timings = []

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


if __name__ == "__main__":

    benchmark(
        "MATCH (n:User) RETURN count(n)",
        "Count Users"
    )

    benchmark(
        "MATCH ()-[r:VOTED]->() RETURN count(r)",
        "Count Relationships"
    )

    benchmark(
        "MATCH (n:User {id:$id}) RETURN n",
        "Point Lookup",
        id="30"
    )

    benchmark(
        """
        MATCH (n:User {id:$id})-[:VOTED]->(m)
        RETURN count(m)
        """,
        "1-Hop Traversal",
        id="30"
    )

    benchmark(
        """
        MATCH (n:User {id:$id})-[:VOTED]->()-[:VOTED]->(m)
        RETURN count(m)
        """,
        "2-Hop Traversal",
        id="30"
    )

    benchmark(
        """
        MATCH (n:User {id:$id})
              -[:VOTED]->()
              -[:VOTED]->()
              -[:VOTED]->(m)
        RETURN count(m)
        """,
        "3-Hop Traversal",
        id="30"
    )

    benchmark(
        """
        MATCH (u:User)
        WHERE u.id = $id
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
        "Aggregation",
    )

    driver.close()