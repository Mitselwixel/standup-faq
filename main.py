import os

ENTRY = (
    "Shipped the FAQ, today I'm answering the questions the FAQ was built "
    "to prevent; blocked on approval to link anyone to the FAQ."
)

assert len(ENTRY) <= 160
assert "\n" not in ENTRY

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
