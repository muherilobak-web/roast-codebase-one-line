import os

ROAST = "Your test suite is 94% mocks, so the only thing this codebase has ever proven is how convincingly it can lie to itself."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "output")
    else:
        path = "output"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
