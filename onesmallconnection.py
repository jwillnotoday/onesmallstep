import time
import subprocess
import yaml

steps = 20
position = 0

print("A journey begins...\n")


destination = input("Where would you like to walk? ")

subprocess.run(
    "echo Walking towards " + destination,
    shell=True
)

for step in range(1, steps + 1):
    position += 1

    print(" " * position + "🚶")
    print(f"Step {step}: Moving forward...")

    time.sleep(0.3)

print("\nThe journey continues...")