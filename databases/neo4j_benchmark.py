import os
import time
from dotenv import load_dotenv
from neo4j import GraphDatabase
from datasets.loader import read_dataset

load_dotenv()

URI = os.getenv("NEO4J_URI")
USERNAME = os.getenv("NEO4J_USERNAME")
PASSWORD = os.getenv("NEO4J_PASSWORD")

driver = GraphDatabase.driver(
    URI,
    auth=(USERNAME, PASSWORD)
)


def create_graph(tx, batch):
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

    BATCH_SIZE = 500

    start = time.perf_counter()

    with driver.session(database=os.getenv("NEO4J_DATABASE")) as session:

        for i in range(0, len(edges), BATCH_SIZE):

            batch = [
                {"source": s, "target": t}
                for s, t in edges[i:i+BATCH_SIZE]
            ]

            session.execute_write(create_graph, batch)

            print(f"Loaded {min(i+BATCH_SIZE, len(edges))}/{len(edges)}")

    end = time.perf_counter()

    total = end - start

    print("\n========== LOAD COMPLETE ==========")
    print(f"Relationships Loaded : {len(edges)}")
    print(f"Total Time           : {total:.2f} seconds")
    print(f"Relationships/Second : {len(edges)/total:.2f}")



if __name__ == "__main__":
    try:
        driver.verify_connectivity()
        print("✅ Connected Successfully!")

        load_dataset()

    finally:
        driver.close()