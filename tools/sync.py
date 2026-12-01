#!/usr/bin/env python3
"""Keep this repository and an Anokos checkout's copy of FdeFa the same.

FdeFa lives in two places: here (src/) and in Anokos, at
src/DesktopEnvironments/FdeFa. This copies files byte for byte, one way:

    python tools/sync.py to-anokos      # src/ -> <anokos>/src/DesktopEnvironments/FdeFa
    python tools/sync.py from-anokos    # the other way, after a change made in Anokos
    python tools/sync.py diff           # list the differences, write nothing

Files the other side has and this side doesn't are deleted (to-anokos and
from-anokos), so a removal travels too. Task Monitor is left alone on both
sides: its files (TaskMonitor/ and Icons/TaskMonitor*.GFX) come from the
AnokosTaskMonitor repository and its tools/install.py.

--anokos picks the checkout (default: ../Anokos). --check reports what
to-anokos or from-anokos would do without writing.
"""

import argparse
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(HERE, "src")
FDE = os.path.join("src", "DesktopEnvironments", "FdeFa")


def owned(rel):
    """Is rel (a path inside FdeFa, with /) FdeFa's, not Task Monitor's?"""
    return not (rel.startswith("TaskMonitor/") or rel.startswith("Icons/TaskMonitor"))


def files(root):
    """{relative path with /: absolute path} of the FdeFa files under root."""
    res = {}
    for d, dirs, names in os.walk(root):
        dirs[:] = [x for x in dirs if not x.startswith(".")]
        for n in names:
            p = os.path.join(d, n)
            rel = os.path.relpath(p, root).replace(os.sep, "/")
            if owned(rel):
                res[rel] = p
    return res


def read(p):
    with open(p, "rb") as f:
        return f.read()


def plan(src_root, dst_root):
    """(new, changed, deleted) relative paths to make dst like src."""
    s, d = files(src_root), files(dst_root)
    new = sorted(r for r in s if r not in d)
    changed = sorted(r for r in s if r in d and read(s[r]) != read(d[r]))
    deleted = sorted(r for r in d if r not in s)
    return new, changed, deleted


def apply(src_root, dst_root, check):
    new, changed, deleted = plan(src_root, dst_root)
    for r in new + changed:
        if not check:
            dst = os.path.join(dst_root, *r.split("/"))
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            with open(dst, "wb") as f:
                f.write(read(os.path.join(src_root, *r.split("/"))))
    for r in deleted:
        if not check:
            os.remove(os.path.join(dst_root, *r.split("/")))
    return new, changed, deleted


def report(new, changed, deleted, verb):
    if not (new or changed or deleted):
        print("The same: nothing to do.")
        return
    for title, lst in ((f"new ({verb})", new), (f"changed ({verb})", changed),
                       (f"deleted ({verb})", deleted)):
        if lst:
            print(f"{title}: {len(lst)}")
            for r in lst:
                print("  " + r)


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("what", choices=["to-anokos", "from-anokos", "diff"])
    ap.add_argument("--anokos", default=os.path.join(os.path.dirname(HERE), "Anokos"),
                    help="the Anokos checkout (default: ../Anokos)")
    ap.add_argument("--check", action="store_true", help="only report")
    a = ap.parse_args(argv)
    anokos = os.path.join(os.path.abspath(a.anokos), FDE)
    if not os.path.isfile(os.path.join(anokos, "Load.TC")):
        raise SystemExit(f"{anokos}/Load.TC not found: is {a.anokos} an Anokos checkout?")
    if a.what == "diff":
        new, changed, deleted = plan(SRC, anokos)
        print("Differences, as to-anokos would apply them:")
        report(new, changed, deleted, "to-anokos")
        return 0
    if a.what == "to-anokos":
        res = apply(SRC, anokos, a.check)
    else:
        res = apply(anokos, SRC, a.check)
    report(*res, "would be" if a.check else "done")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
