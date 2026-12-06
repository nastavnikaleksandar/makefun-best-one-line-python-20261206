import os

ONE_LINER = "x={int(k)for k in open(0).read().split()};print(next(i for i in range(1,len(x)+2)if i not in x))"


def main():
    if not 1 <= len(ONE_LINER) <= 500:
        raise ValueError("ONE_LINER must contain 1–500 characters")
    if not ONE_LINER.strip() or "\n" in ONE_LINER or "\r" in ONE_LINER:
        raise ValueError("ONE_LINER must be nonblank and occupy one physical line")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    if output_dir == "/output":
        if not os.path.isdir(output_dir):
            raise FileNotFoundError("The grader-provided /output directory must already exist")
    else:
        os.makedirs(output_dir, exist_ok=True)
        if not os.path.isdir(output_dir):
            raise NotADirectoryError(output_dir)

    temp_path = os.path.join(output_dir, ".entry.tmp")
    entry_path = os.path.join(output_dir, "entry.txt")
    try:
        with open(temp_path, "w", encoding="utf-8", newline="") as stream:
            stream.write(ONE_LINER)
        os.chmod(temp_path, 0o644)
        os.replace(temp_path, entry_path)
    except BaseException:
        try:
            os.unlink(temp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()