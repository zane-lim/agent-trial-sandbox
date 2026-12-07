"""SPEC §6.2 step 3: every entry of the merged tree T under src/ must be a 100644/100755 blob (no symlink,
submodule or anything else can then be materialized). Usage: python3 base/ci/tree_check.py T (cwd = base)."""
import subprocess
import sys


def main(tree):
    p = subprocess.run(["git", "ls-tree", "-r", "-z", tree, "--", "src/"], capture_output=True)
    if p.returncode != 0:
        print("tree_check: git ls-tree failed")
        sys.exit(1)
    for rec in filter(None, p.stdout.split(b"\0")):
        meta, path = rec.split(b"\t", 1)
        mode, kind, _ = meta.split(b" ")
        if kind != b"blob" or mode not in (b"100644", b"100755"):
            print("tree_check: an entry that is not a 100644/100755 blob")  # never the PR-controlled path
            sys.exit(1)
    print("tree_check: ok")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("usage: tree_check.py TREE")
        sys.exit(1)
    main(sys.argv[1])
