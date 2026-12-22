import os

LINE = ("Sorry for leaving you on read - I drafted a reply, read it back, "
        "realized it was a whole feelings essay, and hit send four days too late.")

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(LINE + "\n")
print(LINE)
