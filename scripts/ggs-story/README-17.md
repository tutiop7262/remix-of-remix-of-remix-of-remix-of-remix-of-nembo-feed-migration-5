# Slide 17 — Nail Art (2K)

One composed PNG is both the preview and the download:
`public/ggs-story/ggs-story-17-nail-art.png` (2160x3840, RGB), served with `?v=` in
`src/apps/feed/App.tsx` (`GGS_STORY_17_PNG`). Bump `?v=` after every redraw.

## Inputs (all regenerated with the image model, 2K/4K presets)

1. Background `plate` — from the owner's slide-16 reference `IMG_5158.png`, with the arch
   opening filled flat pure white and the "Massage" plaque removed (two edits, see
   README-16.md for the original wording), then re-rendered sharp at the 4K preset with
   `google/gemini-3.1-flash-image` (`--size 2160x3840`, saved 1536x2752): keep the satin
   background, the braided arch with its white opening, the hair dryer top-left, the round
   badge top-center, the scissors/comb bottom-right, no plaque, no text.
2. Hands — the owner's original `FullSizeRender.jpeg` (1080x1920). The approved brightening
   is reproduced as a per-channel tone curve fitted from `original -> hand.png` (the AI
   brightened copy, 768x1376): bin the source by channel, mean-map, interpolate gaps,
   `maximum.accumulate` for monotone, then `np.interp` per channel onto the full-res photo
   (MAE 8.8 vs 28.7 uncorrected). Cover-fit into the window, UnsharpMask(1.2, 60, 2).
3. Lettering — `judul-nail-art.png` redrawn on pure white at the 2K preset
   (`--size 2048x1365`, saved 2528x1696) with the README-16 wording
   ("Redraw this exact botanical lettering ... crisp clean edges"), keyed by
   `(248 - min channel) / 20` blurred 1.4, trimmed to its bbox.

## Composition (2160x3840)

- Plate resized with Lanczos, UnsharpMask(1.4, 55, 2).
- Window = `min channel >= 246`, `binary_opening(iterations=2)`, largest component,
  `binary_fill_holes` -> x 193-1977, y 631-3184.
- Hand photo cover-fit into the window, feathered with `gaussian_filter(win, 2.4) * 1.6 - 0.3`.
- Plaque: `pw = int(bw * 0.86)`, `ph = 380`, `px0 = (x0 + x1 - pw) // 2`,
  `py0 = min(y1 - 220, 3000)`; rounded rects radius 68 in (196,30,96) / (244,150,190) /
  white / inner (253,240,245) inset 12 (exactly the approved 1x build, doubled).
- Lettering `th = int(ph * 0.88)` (742x334), centred in the plaque.

Checked: pink nail pixels mean RGB 225/136/158 vs 227/140/158 in the approved 1x build
(saturation 0.438 vs 0.431), skin tone unchanged; the served file is 8.1 MB and the
download button's in-page `fetch` returns the full blob.
