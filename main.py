import os

PARTS = [
    "I was going to reply properly, then the microwave beeped,",
    "the dog barked, the baby woke up,",
    "and 'k' walked out of the chaos wearing a tiny helmet.",
]

ENTRY = " ".join(PARTS)


def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


write_entry()
