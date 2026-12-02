# FdeFa

FdeFa, the Fancy Desktop Environment For Anokos, is the default desktop of
[Anokos](https://github.com/LandonDevAnokos/Anokos). It looks like Windows 7 with Aero glass,
with one difference: the start button sits at the right end of the taskbar, in the bottom right
corner. It is written in TerryC and draws
with Anokos's Gfx library and window system.

![The FdeFa desktop](docs/screenshots/desktop.png)

![Notepad, a Terminal, Task Monitor and the start menu](docs/screenshots/windows.png)

## What it has

- **Windows.** Glass frames: what is below shows through blurred (on the GPU on the MacBook Pro
  11,4), with a gloss on the title bar, the window icon, the title with a white glow, and
  minimize, maximize and close buttons that light up under the pointer. Drag to move, drag the
  edges to resize, double click the title bar to maximize.
- **Desktop.** The Starved Rock wallpaper (or any JPEG or GFX file: `FdeWallpaper("~/Pictures/Me.jpg");`),
  and icons for Computer, Anokos User, Recycle Bin and what is in `~/Desktop`.
- **Taskbar.** Pinned File Explorer, Terminal and Notepad; window buttons grouped by app; volume,
  network and power icons; the clock. With a Wi-Fi chip Anokos drives, the network icon shows the
  signal; with a battery it reads (a MacBook), the battery's charge shows as a gauge and a percent.
- **Start menu.** Programs, places, Settings, a box that runs a TerryC command, Shut down, Restart
  and Leave Desktop.
- **Settings.** Window color like Windows 7: 16 colors for the glass, transparency on or off, color
  intensity and a hue, saturation and brightness mixer; changes show at once. Also the desktop
  background.
- **Apps.** File Explorer (address bar, search, navigation pane, details list, Recycle Bin),
  Notepad, Terminal, Photo Viewer, the Wi-Fi window, and Task Monitor (from
  [AnokosTaskMonitor](https://github.com/LandonDevAnokos/AnokosTaskMonitor)).
- **Scale.** On screens 1400 pixels tall or more everything is drawn at twice the size.

The [Anokos manual's desktop page](https://github.com/LandonDevAnokos/Anokos/blob/main/docs/manual/desktop.md#fdefa)
describes all of it, and the Gfx and Wnd layers FdeFa is built on.

## Files

| Path | What |
| --- | --- |
| `src/Load.TC` | compiles FdeFa and registers it (`DeskEnvAdd`) |
| `src/FdeDefs.TC` | globals, the UI scale, fonts, the icon cache, file types, settings |
| `src/FdeFrame.TC` | the Aero window frame (`wnd.decor`, `wnd.part`) and the theme |
| `src/FdeMenu.TC` | popup menus |
| `src/FdeApps.TC` | message boxes, buttons, Terminal, Photo Viewer, opening files |
| `src/FdeNote.TC` | Notepad |
| `src/FdeExpl.TC` | File Explorer |
| `src/FdeWifi.TC` | the Wi-Fi window and the tray's signal bars |
| `src/FdeDesk.TC` | wallpaper and desktop icons |
| `src/FdeBar.TC` | taskbar, tray, clock, start button and start menu |
| `src/FdeSettings.TC` | Settings: window color, desktop background |
| `src/FdeMain.TC` | the FdeFa task and `FdeFaStart` |
| `src/Icons/` | icons and buttons as GFX files, made by Anokos's `tools/fdefa_art.py` |
| `src/Wallpapers/StarvedRock.jpg` | the default wallpaper |
| `tools/sync.py` | copies FdeFa between this repository and an Anokos checkout |
| `tools/try.py` | syncs, builds the Anokos image and boots it in QEMU |
| `tools/test_qemu.py`, `tools/FdeTest.TC` | boots Anokos in QEMU and goes through Settings, saving screenshots |

## FdeFa in Anokos

Anokos keeps a copy of FdeFa in `src/DesktopEnvironments/FdeFa`, so Anokos builds on its own.
This repository is where FdeFa is developed; `tools/sync.py` keeps the two the same, byte for
byte:

```sh
python tools/sync.py diff          # what differs
python tools/sync.py to-anokos     # this repository -> ../Anokos
python tools/sync.py from-anokos   # ../Anokos -> this repository
```

`--anokos PATH` picks another checkout. Task Monitor's files (`TaskMonitor/`,
`Icons/TaskMonitor*.GFX`) are left alone: they come from its own repository.

## Trying it

With an Anokos checkout next to this one, Python 3 and QEMU:

```sh
python tools/try.py
```

copies FdeFa into the checkout, builds the image and boots it in QEMU; the screenshot is
`../Anokos/build/run.png`. FdeFa is JIT-compiled at boot, so the kernel doesn't need rebuilding.
`../Anokos/build/Anokos.img` is the image to write to a USB drive.

## License

GPL-2.0, like Anokos (see [LICENSE](LICENSE)). The fonts FdeFa draws with are DejaVu, kept in
Anokos. This was written with AI (Claude) at the direction of the Anokos maintainer.
