# Hassle-Free Services website

Static website for Hassle-Free Services (New York errands, package hub, cleaning and non-medical companion care).

- `*.html`, `assets/`, `sitemap.xml`, `robots.txt`: the live site, ready to host (Netlify, Cloudflare Pages, Vercel, GitHub Pages).
- `Hassle-Free-Services-Website-Preview.html`: the whole site in one file, with "Needs your OK" tags, for sending to the client.
- `build/`: Python generator. All prices and facts are in `build/data.py`.
- `HANDOFF.md`: full project notes, the open questions for the client, and launch steps.

## Build
```
cd build
python3 build.py                 # live site into the repo root
PREVIEW=1 python3 build.py       # tagged preview pages into preview-src/
python3 bundle.py                # single-file preview into preview/index.html
```
