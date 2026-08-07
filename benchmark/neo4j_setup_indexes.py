import os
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

with driver.session(database=DATABASE) as session:
    session.run("""
    CREATE INDEX user_id_index IF NOT EXISTS
    FOR (u:User)
    ON (u.id)
    """).consume()

print("Index created successfully!")

driver.close()