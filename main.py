import os

LINE = "One star: the concierge sleeps in my bed, the minibar is just a water bowl, and they charged us extra for the hair on everything."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
assert 1 <= len(LINE) <= 159, len(LINE)
assert LINE.count("\n") == 0
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
