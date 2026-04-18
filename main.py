import random

text = input("Enter text: ")

result = "".join(
    c.upper() if random.choice([True, False]) else c.lower()
    for c in text
)

print("🔀 Random case:", result)
