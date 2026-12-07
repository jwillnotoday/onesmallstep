import time

steps = 10
position = 0

print("A journey begins...\n")

for step in range(1, steps + 1):
    position += 1

    print(" " * position + "🚶")
    print(f"Step {step}: Moving forward...")

    time.sleep(0.3)

print("\nThe journey continues...")