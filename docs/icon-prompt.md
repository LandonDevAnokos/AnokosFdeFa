# Prompt for new FdeFa icons

Paste everything below the line into ChatGPT (with image generation). Ask for a few icons
per message; it does better with small batches. Save each image with the file name given.

---

You are designing the icon set for FdeFa, the desktop of a hobby operating system called Anokos.
FdeFa looks like Windows 7 with Aero glass: a translucent dark-blue glass taskbar, glass window
frames, a photo wallpaper of autumn forest and river. The icons must be in
that glossy, friendly, late-2000s style.
**Style for every icon**

- Glossy and slightly 3D: soft gradients, a gentle top-left light source, a thin darker outline,
  a small highlight, a soft shadow under the object (no hard drop shadows that touch the edge).
- Simple, bold silhouettes that still read at 16x16 pixels. No text, no tiny details, no thin
  lines.
- A consistent palette across the set: sky blues, warm folder yellow, clean whites and greys,
  with a few accent colors (green, orange, red) where an icon needs one.
- **Transparent background** (PNG with alpha). No background squares, no frames, no glow filling
  the canvas. Leave about 6% empty margin on every side.
- Front-facing or a slight three-quarter view, the same for all similar icons (all documents the
  same page shape, all folders the same folder shape).

**Size and format**

- Desktop and app icons: one PNG each, **256x256**, transparent. I will scale them down to 96, 64,
  48, 32, 24 and 16 pixels myself, so the design must survive that.
- Exact pixel sizes are given for the buttons below; make those at exactly that size.
- One image per file. File names exactly as written.

**Desktop, folder and app icons (256x256)**

1. `Computer.png`: a modern desktop monitor showing a blue screen with a soft light streak.
2. `UserFolder.png`: a yellow folder with a simple friendly person silhouette on it (the user's
   home folder).
3. `Folder.png`: a plain yellow folder, slightly open, with a sheet of paper inside.
4. `Documents.png`: the yellow folder with a stack of written pages coming out.
5. `Pictures.png`: the yellow folder with a small landscape photo in it.
6. `Music.png`: the yellow folder with a music note on it.
7. `Videos.png`: the yellow folder with a film strip.
8. `Downloads.png`: the yellow folder with a blue down arrow.
9. `Favorites.png`: a golden star.
10. `Libraries.png`: three upright books or binders side by side, different colors.
11. `Drive.png`: an internal hard drive, silver, seen at a slight angle, with a small green light.
12. `Network.png`: two small monitors linked by a cable, or a globe with a network cable.
13. `RecycleBin.png`: an empty translucent recycling bin, blue-grey glass, with a recycling arrow
    motif (original, not the official symbol).
14. `RecycleBinFull.png`: the same bin with crumpled paper inside.
15. `Explorer.png`: a yellow folder with a magnifying glass (the file manager).
16. `Terminal.png`: a black command window with a green prompt `>_` (the only allowed "text").
17. `Notepad.png`: a lined notepad with a spiral binding and a pencil.
18. `ImageViewer.png`: a framed photo of mountains and sky.
19. `TaskMonitor.png`: a small monitor showing a green line graph on black.
20. `Settings.png`: a silver gear with a blue center.
21. `Search.png`: a magnifying glass with a glass lens.
22. `Power.png`: a round red-orange button with a power symbol.
23. `FileGeneric.png`: a white page with a folded corner.
24. `FileText.png`: the page with lines of text.
25. `FileCode.png`: the page with curly braces `{ }` in blue.
26. `FileImage.png`: the page with a small landscape picture on it.
27. `FileBin.png`: the page with a grid of small grey blocks (binary data).

**Taskbar tray icons (48x48 each, white)**

These sit on a dark glass taskbar: white glyphs with a faint dark outline for contrast,
transparent background, flat (no gradients).

28. `TraySpeaker.png`: a speaker with sound waves.
29. `TrayNetwork.png`: a small monitor with a network plug (wired network).
30. `TrayBattery.png`: a horizontal battery outline, empty inside.

**Start button (128x128, three files)**

A round glass orb, deep blue with a glossy top highlight, with an original emblem in the middle
(a simple stylized compass rose or four-point star, not a window logo).

31. `StartOrb.png`: normal.
32. `StartOrbHot.png`: the same, brighter, glowing (mouse over).
33. `StartOrbDown.png`: the same, darker, pressed in.

**Window caption buttons**

Glass buttons for the top-right corner of a window, rounded corners, joined in a row. Exact
sizes. Four states each: `N` normal, `H` hover (brighter), `D` pressed (darker), `I` inactive
window (faded, grey).

34. Close, **96x40**, red glass with a white X: `CapCloseN.png`, `CapCloseH.png`,
    `CapCloseD.png`, `CapCloseI.png`.
35. Minimize, **56x40**, blue-white glass with a short white bar at the bottom:
    `CapMinN.png`, `CapMinH.png`, `CapMinD.png`, `CapMinI.png`.
36. Maximize, **56x40**, the same glass with a white square outline: `CapMaxN.png`,
    `CapMaxH.png`, `CapMaxD.png`, `CapMaxI.png`.
37. Restore, **56x40**, the same glass with two overlapping square outlines: `CapResN.png`,
    `CapResH.png`, `CapResD.png`, `CapResI.png`.

**File Explorer back and forward buttons (52x52)**

Round glass buttons, blue, with a white arrow. States: `N` normal, `H` hover (brighter), `X`
disabled (grey, faded).

38. Back (arrow pointing left): `NavBackN.png`, `NavBackH.png`, `NavBackX.png`.
39. Forward (arrow pointing right): `NavFwdN.png`, `NavFwdH.png`, `NavFwdX.png`.

Start with items 1 to 6. After each batch I will tell you what to change; keep the style the
same across batches.
