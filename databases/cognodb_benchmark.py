import os
import time
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parent.parent))

from dotenv import load_dotenv
from neo4j import GraphDatabase
from datasets.loader import read_dataset

load_dotenv()

URI = os.getenv("COGNODB_URI")
USERNAME = os.getenv("COGNODB_USERNAME")
PASSWORD = os.getenv("COGNODB_PASSWORD")

driver = GraphDatabase.driver(
    URI,
    auth=(USERNAME, PASSWORD)
)

BATCH_SIZE = 500


def create_batch(tx, batch):
    tx.run(
        """
        UNWIND $batch AS row
        MERGE (a:User {id: row.source})
        MERGE (b:User {id: row.target})
        MERGE (a)-[:VOTED]->(b)
        """,
        batch=batch,
    )


def load_dataset():
    edges = read_dataset()

    total_relationships = len(edges)

    unique_nodes = set()
    for s, t in edges:
        unique_nodes.add(s)
        unique_nodes.add(t)

    total_nodes = len(unique_nodes)

    start = time.perf_counter()

    with driver.session() as session:

        for i in range(0, total_relationships, BATCH_SIZE):

            batch = [
                {"source": s, "target": t}
                for s, t in edges[i:i + BATCH_SIZE]
            ]

            session.execute_write(create_batch, batch)

            print(f"Loaded {min(i + BATCH_SIZE, total_relationships)}/{total_relationships}")

    end = time.perf_counter()

    elapsed = end - start

    print("\n========== LOAD COMPLETE ==========")
    print(f"Nodes Loaded         : {total_nodes}")
    print(f"Relationships Loaded : {total_relationships}")
    print(f"Total Time           : {elapsed:.2f} seconds")
    print(f"Nodes/Second         : {total_nodes / elapsed:.2f}")
    print(f"Relationships/Second : {total_relationships / elapsed:.2f}")


if __name__ == "__main__":

    try:
        with driver.session() as session:
            result = session.run("RETURN 1 AS value")
            print("✅ Connected Successfully!")
            print("Database returned:", result.single()["value"])

        load_dataset()

    finally:
        driver.close()