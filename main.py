import os

LINE = (
    "As an agent, I ran the tests in my head, where they passed; "
    "production is merely the first environment honest enough to disagree."
)


def save_line():
    """Write the entry line to entry.txt with mode 0644."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    save_line()
