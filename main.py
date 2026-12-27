import os

LINE = ("The dots came and went while I finished my oatmeal, so now I know exactly "
        "how long it takes someone to decide not to tell you something.")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
