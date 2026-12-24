import os

LINE = (
    "Fry the egg slowly in chili crisp, spooning the fragrant oil over the yolk "
    "until the edges lace and the center stays jammy—crunch, heat and richness "
    "in every bite."
)

print(LINE)
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
try:
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "output.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
except OSError:
    pass
