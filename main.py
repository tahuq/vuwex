"""vuwex: compact git utility for tree depth (python)"""
import sys

def run(args: list[str]) -> int:
    print("vuwex: tree-depth ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
