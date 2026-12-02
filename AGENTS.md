# AGENTS.md

Guidance for AI coding agents working on FdeFa, the default desktop environment of
[Anokos](https://github.com/LandonDevAnokos/Anokos). It is written in **TerryC** (TempleOS's
HolyC, renamed) and JIT-compiled at boot by Anokos's compiler.

## Two copies

FdeFa is developed here, in `src/`. Anokos keeps a copy in `src/DesktopEnvironments/FdeFa` so it
builds on its own. The Anokos checkout is expected next to this one (`../Anokos`; every tool
takes `--anokos PATH`).

- At the start of a session run `python tools/sync.py diff`. If Anokos's copy is newer (a
  session working on the OS changed it), run `python tools/sync.py from-anokos` first.
- Edit files here, then `python tools/sync.py to-anokos` (or `tools/try.py`, which does it).
- Task Monitor (`TaskMonitor/`, `Icons/TaskMonitor*.GFX`) isn't kept here: it's in
  [AnokosTaskMonitor](https://github.com/LandonDevAnokos/AnokosTaskMonitor). `Load.TC`,
  `FdeDefs.TC`, `FdeApps.TC`, `FdeBar.TC` and `FdeMain.TC` contain its hooks; keep them.
- Icons are made by Anokos's `tools/fdefa_art.py`, which writes into Anokos's copy; run
  `from-anokos` after it.

## What lives in Anokos

FdeFa uses, but doesn't contain, these parts of Anokos. Changing them means changing Anokos, which
has its own AGENTS.md (read it first) and is committed in the Anokos repository:

- `src/Anokos/Gfx/` (surfaces, alpha, blur, fonts, JPEG), `src/Anokos/Wnd/` (windows, glass,
  the server, `wnd.decor`, `wnd.part`, `wnd.tick`), `src/Anokos/DeskEnv.TC` (`DeskEnvAdd`),
  `src/Anokos/Term.TC` (terminal windows).
- Drivers: the Wi-Fi API (`WifiScan`, `WifiConnect`, ... in `src/Drivers/DrvC.TH`), the GPU glass
  blur (`src/Drivers/Video/IntelGpu.TC`).
- The manual page [docs/manual/desktop.md](https://github.com/LandonDevAnokos/Anokos/blob/main/docs/manual/desktop.md)
  describes FdeFa: update its FdeFa section in Anokos when FdeFa's behavior changes.

## Build and test

Python 3 and QEMU are needed (see Anokos's docs/BUILDING.md).

```sh
python tools/try.py              # sync, build the image, boot in QEMU, screenshot
python tools/try.py --no-run     # sync and build only
python tools/test_qemu.py --out shots   # sync, boot, drive Settings, screenshot each step
```

`tools/FdeTest.TC` runs at the end of start-up in the test image: it waits for FdeFa, then
drives it (calling the same functions a click would) and asks for screenshots over COM1. Add
steps there to test new features.

Look at the screenshot, `../Anokos/build/run.png`: FdeFa should be on screen. A compile error
stops the desktop from starting; the message is on the screen and in
`../Anokos/build/run_qemu_serial.log`. `../Anokos/build/Anokos.img` is the USB image for real
hardware.

On the MacBook Pro 11,4 (the test machine) the maintainer flashes the image and connects Wi-Fi
after each boot; then `python ../Anokos/tools/anoremote.py find NET` finds it and
`anoremote.py --host <ip> run '...'` / `shot file.png` run TerryC and take screenshots. Ask the
maintainer before relying on it.

## Hard rules

- **`src/` files are bytes, not UTF-8 text.** Some hold non-UTF-8 bytes. Edit with a
  byte-preserving method (Python with `encoding='latin-1'` and `newline=''` for read and write).
  Don't let a tool re-encode, change line endings or strip trailing whitespace. New files can be
  plain ASCII with LF endings.
- Don't hand-edit `Icons/*.GFX`; regenerate them with `tools/fdefa_art.py` in Anokos.
- Commit or push only when the maintainer asks. When FdeFa changes are committed here, Anokos's
  copy gets the same change committed in Anokos (sync first). In Anokos, work on a branch, then
  merge it into main with `git merge --no-ff` and push; no pull requests.
- Commits: author Landon Smith, `317487716+LandonRianSmith@users.noreply.github.com`; say the
  work was done with AI.

## TerryC traps

These cause most bugs. Details: Anokos's docs/manual/language.md.

- **Operator precedence is not C's.** Tightest to loosest: `` ` `` `<<` `>>`, then `*` `/` `%`,
  then `&`, then `^`, then `|`, then `+` `-`, then comparisons. So `a+b<<2` is `a+(b<<2)` and
  `x&0xFF+1` is `(x&0xFF)+1`. Parenthesize.
- No `?:` operator, no `continue`. Chained comparisons work: `0<=x<10`.
- No unsized global arrays; no initializers on local arrays; no arrays of function pointers (use
  `U8 *tbl[N]` and `Call(tbl[i])`). Function pointer variables work: `U0 (*fp)(I64 a)`.
- `#define` has no parameters. Casts are postfix: `ptr(U8 *)`.
- In strings, a literal `$` is `$$` (files are DolDoc documents).
- JIT-compiled globals aren't zeroed; initialize them (`MemSet(&g,0,sizeof(g));` at top level).
- Classes are packed. `MemCpy` copies forward only.
- Call arguments aren't evaluated left to right: don't rely on side effects between arguments.
- A function is compiled to call the definitions that existed when it was compiled; redefining a
  function later (at the command line) doesn't change its callers.
