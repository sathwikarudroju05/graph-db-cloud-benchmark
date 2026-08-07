import sys
import time
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

import kuzu
from datasets.loader import read_dataset

from pathlib import Path

Path("kuzu_db").mkdir(exist_ok=True)

DB_PATH = "kuzu_db/benchmark.kuzu"
db = kuzu.Database(DB_PATH)

conn = kuzu.Connection(db)

conn.execute("DROP TABLE IF EXISTS User")

conn.execute("""
CREATE NODE TABLE User(
    id STRING,
    PRIMARY KEY(id)
)
""")

conn.execute("""
CREATE REL TABLE VOTED(
    FROM User TO User
)
""")

edges = read_dataset()

unique_nodes = set()

start = time.perf_counter()

for source, target in edges:

    unique_nodes.add(str(source))
    unique_nodes.add(str(target))

for node in unique_nodes:
    conn.execute(
        f"INSERT INTO User VALUES('{node}')"
    )

for source, target in edges:

    conn.execute(
        f"""
        MATCH (a:User),(b:User)
        WHERE a.id='{source}' AND b.id='{target}'
        CREATE (a)-[:VOTED]->(b)
        """
    )

end = time.perf_counter()

print("\n========== LOAD COMPLETE ==========")
print(f"Nodes Loaded         : {len(unique_nodes)}")
print(f"Relationships Loaded : {len(edges)}")
print(f"Total Time           : {end-start:.2f} seconds")
print(f"Nodes/Second         : {len(unique_nodes)/(end-start):.2f}")
print(f"Relationships/Second : {len(edges)/(end-start):.2f}")