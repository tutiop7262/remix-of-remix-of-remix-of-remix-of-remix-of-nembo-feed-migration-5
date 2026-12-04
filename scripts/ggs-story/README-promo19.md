# Story 19 · Daftar Promo

Run `python3 scripts/ggs-story/build_promo19.py` from the project root to regenerate the 2160×3840 embedded PNG. Prices, durations, package and contacts come from `promo19.json`; run `python3 scripts/ggs-story/test_promo19.py` after changing those values.

`promo-inputs/` contains source-controlled crops from the owner's uploaded promo reference and the fonts required to reproduce the composition without external services. The photo reference's Massage duration was replaced with the owner's explicit 60-minute instruction. The second reference supplies Paket Happy, its services, price and date range.

Preview and `PrebuiltPngDownload` share `/ggs-story/ggs-story-19-promo.png`. The previous Reflexy artwork remains embedded separately and unchanged. Do not apply `normalize_titles.py` to this promo artwork.

The complete embedded hair-braid frame from covers 17 and 18 surrounds all promo content, without cropping. Their photo difference supplies the opening mask; the logo is removed with interpolated background pixels and the old title plaque is cleared. Regenerate after changing either source cover.

Verified at 491×666: selected GGS Story, selected slide 19, decoded the 2160×3840 image, downloaded through the visible button, and compared the saved file byte-for-byte with the project PNG.

The same build exports Feed 71 to `public/ggs-feed/ggs-feed-71-promo.png` at 2160×2880 (3:4), removing only outer satin space while retaining the entire braid and plaque. Both its preview and download use this embedded file. Verified through the GGS Feed tab and download at 491×666.