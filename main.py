import os

ENTRY = "3 a.m. plot twist: production's down, we're wide awake and on it, your data's safe — next update in 15 minutes."

path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
