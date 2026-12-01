#!/usr/bin/env python3
"""Try FdeFa: copy it into the Anokos checkout, build the image, boot it.

    python tools/try.py                # sync, build, boot in QEMU, screenshot
    python tools/try.py --no-run       # sync and build only
    python tools/try.py --wait 40      # give the desktop longer before the screenshot

It runs tools/sync.py to-anokos, then in the Anokos checkout
`tools/anokos_build.py image` and `tools/anokos_build.py run --headless`.
The image boots to the FdeFa desktop; the screenshot is <anokos>/build/run.png
and the USB image <anokos>/build/Anokos.img. FdeFa is JIT-compiled at boot,
so a compile error shows on the screen and in <anokos>/build/run_qemu_serial.log.
"""

import argparse
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def run(cmd, cwd):
    print("$ " + " ".join(cmd), flush=True)
    r = subprocess.run(cmd, cwd=cwd)
    if r.returncode:
        raise SystemExit(f"failed ({r.returncode}): {' '.join(cmd)}")


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--anokos", default=os.path.join(os.path.dirname(HERE), "Anokos"),
                    help="the Anokos checkout (default: ../Anokos)")
    ap.add_argument("--no-run", action="store_true", help="build the image, don't boot it")
    ap.add_argument("--wait", type=float, help="seconds to wait before the screenshot")
    a = ap.parse_args(argv)
    anokos = os.path.abspath(a.anokos)
    py = sys.executable
    run([py, os.path.join(HERE, "tools", "sync.py"), "to-anokos", "--anokos", anokos], HERE)
    run([py, "tools/anokos_build.py", "image"], anokos)
    if a.no_run:
        return 0
    cmd = [py, "tools/anokos_build.py", "run", "--headless", "--vm-backend", "qemu"]
    if a.wait:
        cmd += ["--wait", str(a.wait)]
    run(cmd, anokos)
    print("screenshot: " + os.path.join(anokos, "build", "run.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
