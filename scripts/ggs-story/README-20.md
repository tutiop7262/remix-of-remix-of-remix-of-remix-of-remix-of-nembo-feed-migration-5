# Story 20 — Smoothing

Satu PNG tertanam menjadi pratinjau dan unduhan: `public/ggs-story/ggs-story-20-smoothing.png` (2160×3840).

Foto asli pemilik disimpan di `title-inputs/smoothing-photo.jpeg`; rambut tidak dibuat ulang atau diubah warnanya. Foto hanya di-resize, dipertajam ringan, dan dipotong ke dalam mask lengkung yang sama dengan Story 17–19.

Lettering botanical `Smoothing` disimpan di `title-inputs/smoothing.png`. Jalankan:

```sh
python3 scripts/ggs-story/compose20.py
python3 -c "import sys; sys.path.insert(0, 'scripts/ggs-story'); from normalize_titles import normalize; normalize(20, 'smoothing')"
```

`normalize_titles.py` memakai tinggi huruf kapital 158 px dan baseline y=3245, sama dengan Story 17–19. Naikkan `?v=` pada `GGS_STORY_20_PNG` setelah setiap perubahan.
