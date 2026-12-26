import os

LINE = "I didn't die at 12%, I clocked out: flashlight, hotspot, and filming your cat in 4K wasn't in my contract."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
