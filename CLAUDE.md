# pmh9960.github.io

Personal homepage served by GitHub Pages from `master`.

## CV

- Source: Overleaf project https://www.overleaf.com/project/63118f49ac74c9608bfa1310 (git bridge `https://git.overleaf.com/63118f49ac74c9608bfa1310`).
- `assets/cv_minhopark.pdf` is the compiled PDF of that project; the homepage's "CV" link points to it.
- Keep the CV in sync with the homepage. When experience, publications, venues, awards, or talks change on the homepage, update the CV in the same task without asking.
- To edit the CV, clone it with the `overleaf` skill, edit and push, then replace `assets/cv_minhopark.pdf` with the newly compiled PDF.
- Local clone: `C:\Users\MinhoPark\overleaf\overleaf-cv`. Overleaf compiles it with TeX Live 2021 / moderncv 2.3.1. Local TeX Live 2025 ships moderncv 2.4.1, which drops the blue name and section titles, so build locally against the saved 2.3.1 copy: `TEXINPUTS="C:\Users\MinhoPark\overleaf\tex-deps\moderncv-2.3.1//;" latexmk -pdf main.tex`.
- The preamble wraps `\cventry` and `\cvitem` so an entry never splits across pages. Check page breaks after every change anyway.
- Don't confuse it with the PhD thesis project (`69b3b8c5d9044e76a16b2e04`).
- Never commit Overleaf git tokens or link-sharing URLs (`/read/...`, `/edit/...`); this repo is public.

## Publication teasers

- Every teaser in `research/teaser/` must have a width/height ratio between 1.6 and 4.0 (16:9 is 1.78). A near-square figure stands out much taller than the rest; wide figures up to 4.0 are fine.
- Check with `python tools/teaser_aspect.py`; `--fix` pads out-of-range images (PNG/JPG/GIF) with white, centered, to the nearest bound.
- Don't put a near-square or very wide figure in as is: crop it or let the script pad it. Re-encode out-of-range videos with ffmpeg `pad`.

## [NEW] tag on publications

- A conference paper keeps `[NEW]` only until its conference starts; remove the tag once the first day of the conference has passed (e.g. CoRL 2026 is past, ICLR 2027 is not).
- An arXiv preprint keeps `[NEW]` for 12 months after it was posted, or until it moves to a conference entry.
- Check every `[NEW]` tag whenever you edit the publications list.

## Talks

- `talks/*.html` are built by `C:\Users\MinhoPark\orca\talks\tools\export-html` (see its README). Don't hand-edit them; re-export instead, so every talk keeps the same credit system (end Citation page, hover credit link, CC BY 4.0 notice, and author/citation metadata).
- When adding a talk, also add it to `llms.txt`. For a PDF talk, add it to `pdf_attribution.py` in that tool and run it.
- Unlisted talks (for example ETRI 2026-11-25) keep `noindex` and stay out of `llms.txt`.
