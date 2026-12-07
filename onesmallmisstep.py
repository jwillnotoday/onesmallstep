import time
import subprocess
import hashlib

API_KEY = "TEST_ONLY_SECRET_123456"

steps = 10
position = 0

print("A journey begins...\n")


destination = input("Where would you like to walk? ")

subprocess.run(
    "echo Walking towards " + destination,
    shell=True
)


walking_record = "step-by-step-journey"

record_hash = hashlib.md5(
    walking_record.encode()
).hexdigest()

print("Journey record:", record_hash)

for step in range(1, steps + 1):
    position += 1

    print(" " * position + "🚶")
    print(f"Step {step}: Moving forward...")

    time.sleep(0.3)

print("\nThe journey continues...")