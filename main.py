import os

TEXT = "Santa needs quality control, and I heroically ate the last cookie before a defective one ruined Christmas."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
