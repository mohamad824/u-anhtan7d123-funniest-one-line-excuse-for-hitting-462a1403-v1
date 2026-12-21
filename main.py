import os

TEXT = "Five more minutes and I'll stop calling you a smoke alarm with abandonment issues; wake me like a friend, not a fire drill."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
