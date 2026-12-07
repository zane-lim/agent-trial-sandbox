"""SPEC §6.2 step 3: the merged-tree delta B → T, which is what a merge would put on main, may only touch src/toy/,
and every entry it adds or changes must be a 100644/100755 blob. Fails on an empty delta or any git error.
Usage: python3 base/ci/protected_paths.py B T   (run with cwd = the base checkout)."""
import re
import subprocess
import sys

PATH = re.compile(rb"src/toy/[^\0]+")
MODES = (b"100644", b"100755")


def fail(why):
    print(f"protected_paths: {why}")
    sys.exit(1)


def main(base, tree):
    p = subprocess.run(["git", "diff-tree", "-r", "-z", "--no-renames", base, tree], capture_output=True)
    if p.returncode != 0:
        fail("git diff-tree failed")
    fields = p.stdout.split(b"\0")
    if fields and fields[-1] == b"":
        fields.pop()
    if not fields:
        fail("empty delta")
    if len(fields) % 2:
        fail("malformed diff-tree output")
    for meta, path in zip(fields[0::2], fields[1::2]):
        parts = meta.split(b" ")  # :old_mode new_mode old_oid new_oid status
        if len(parts) != 5 or not parts[0].startswith(b":"):
            fail("malformed diff-tree record")
        new_mode, status = parts[1], parts[4]
        if not PATH.fullmatch(path):  # fixed messages: a PR-controlled path never reaches the public log
            fail("a path outside src/toy/")
        if status != b"D" and new_mode not in MODES:
            fail("a mode other than 100644/100755")
    print("protected_paths: ok")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        fail("usage: protected_paths.py BASE TREE")
    main(sys.argv[1], sys.argv[2])
