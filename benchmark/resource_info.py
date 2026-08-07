import os
from dotenv import load_dotenv

load_dotenv()

print("=" * 50)
print("CognoDB Resource Information")
print("=" * 50)

print("URI                 : Loaded from .env")
print("Tier                : Free (c0)")
print("vCPU                : 0.5")
print("RAM                 : 256 MB")
print("Disk                : 1 GB")

print()
print("Observable Metrics")
print("------------------------------")
print("Memory Usage        : Not Observable")
print("Stored Data Size    : Not Observable")
print("CPU Usage           : Not Observable")