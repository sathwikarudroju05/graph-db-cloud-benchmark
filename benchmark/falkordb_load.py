import os
import sys
import time
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from dotenv import load_dotenv
from falkordb import FalkorDB
from datasets.loader import read_dataset

load_dotenv()

HOST = os.getenv("FALKORDB_HOST")
PORT = int(os.getenv("FALKORDB_PORT"))
USERNAME = os.getenv("FALKORDB_USERNAME")
PASSWORD = os.getenv("FALKORDB_PASSWORD")
GRAPH_NAME = os.getenv("FALKORDB_GRAPH")


db = FalkorDB(
    host=HOST,
    port=PORT,
    username=USERNAME,
    password=PASSWORD,
)

graph = db.select_graph(GRAPH_NAME)

BATCH_SIZE = 500
def clear_graph():
    try:
        graph.query("MATCH (n) DETACH DELETE n")
        print("Existing graph cleared.")
    except Exception as e:
        print("Graph already empty or couldn't clear:", e)


def load_dataset():

    edges = read_dataset()

    total = len(edges)
    unique_nodes = set()

    start = time.perf_counter()

    loaded = 0

    db_conn = db
    graph_conn = graph

    while loaded < total:

        source, target = edges[loaded]

        try:

            unique_nodes.add(source)
            unique_nodes.add(target)

            graph_conn.query(
                """
                MERGE (a:User {id:$source})
                MERGE (b:User {id:$target})
                MERGE (a)-[:VOTED]->(b)
                """,
                params={
                    "source": str(source),
                    "target": str(target),
                },
            )

            loaded += 1

            if loaded % 100 == 0:
                print(f"Loaded {loaded}/{total}")

        except Exception:

            print(f"\nConnection lost at {loaded}. Reconnecting...")

            time.sleep(5)

            db_conn = FalkorDB(
                host=HOST,
                port=PORT,
                username=USERNAME,
                password=PASSWORD,
            )

            graph_conn = db_conn.select_graph(GRAPH_NAME)

    end = time.perf_counter()

    print("\n========== LOAD COMPLETE ==========")
    print(f"Nodes Loaded         : {len(unique_nodes)}")
    print(f"Relationships Loaded : {total}")
    print(f"Total Time           : {end-start:.2f} seconds")
    print(f"Nodes/Second         : {len(unique_nodes)/(end-start):.2f}")
    print(f"Relationships/Second : {total/(end-start):.2f}")

if __name__ == "__main__":

    graph.query("RETURN 'Connected Successfully'")

    print("Connected Successfully!")

    clear_graph()

    load_dataset()