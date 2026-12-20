import os

REVIEW = "My alarm clock and I have a beautiful relationship: it screams, I negotiate, we compromise through nine snoozes, and I'm still late."

assert len(REVIEW) <= 140, "review must fit in 140 characters"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(REVIEW + "\n")
print(REVIEW)
