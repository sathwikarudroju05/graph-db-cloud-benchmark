from dotenv import load_dotenv
import os

load_dotenv()

print("=" * 50)
print("Memgraph Cloud Resource Information")
print("=" * 50)

print(f"Host                : 51.102.75.247")
print(f"Port                : 7687")

print("Tier                : Free Cloud")
print("vCPU                : 0.5")
print("RAM                 : 256 MB")
print("Disk                : 1 GB")

print()
print("Observable Metrics")
print("-" * 30)

print("Memory Usage        : Not Observable")
print("Stored Data Size    : Not Observable")
print("CPU Usage           : Not Observable")