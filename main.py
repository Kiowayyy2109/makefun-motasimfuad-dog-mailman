import os

LINE = "The mailman is a 10/10 villain, zero stars for delivery speed, would bark at again."

LIMIT = 200
if len(LINE) != 83 or len(LINE) > LIMIT:
    raise SystemExit(f"line must be 83 chars, got {len(LINE)}")

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

# A dog's review: villain rating high, delivery speed zero.
