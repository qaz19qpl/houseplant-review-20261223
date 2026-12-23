import os

LINE = (
    "Rating: Needs Improvement. Strengths: heartfelt apologies. "
    "Development areas: water, light. Four yellow leaves attached as evidence; "
    "requesting transfer to the neighbour who house-sat in August."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
