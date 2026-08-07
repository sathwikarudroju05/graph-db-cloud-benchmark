import os
from dotenv import load_dotenv

load_dotenv()

print("=" * 50)
print("Neo4j Resource Information")
print("=" * 50)

print(f"URI                 : {os.getenv('NEO4J_URI')}")
print("Tier                : Aura Free")
print("vCPU                : Shared")
print("RAM                 : 512 MB")
print("Storage             : 1 GB")

print("\nObservable Metrics")
print("-" * 30)
print("Memory Usage        : Not Observable")
print("Stored Data Size    : Not Observable")
print("CPU Usage           : Not Observable")