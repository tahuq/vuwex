"""vuwex: compact git utility for tree depth (python)"""
import sys


def depth(path: str) -> int:
    """Number of directory levels above the file name, e.g. a/b/c.txt is 2."""
    return len([part for part in path.strip("/").split("/") if part]) - 1


def read_paths(text: str) -> list[str]:
    return [line.strip() for line in text.splitlines() if line.strip()]


def run(args: list[str]) -> int:
    if len(args) != 1:
        print("vuwex: usage: main.py FILE|-", file=sys.stderr)
        return 2
    try:
        if args[0] == "-":
            text = sys.stdin.read()
        else:
            with open(args[0], encoding="utf-8") as handle:
                text = handle.read()
    except (OSError, UnicodeDecodeError) as exc:
        print(f"vuwex: cannot read input: {exc}", file=sys.stderr)
        return 2
    paths = read_paths(text)
    if not paths:
        print("vuwex: no paths", file=sys.stderr)
        return 2
    deepest = max(paths, key=lambda p: (depth(p), p))
    print(f"vuwex: {len(paths)} paths, deepest {depth(deepest)} ({deepest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
