# jijoonsong.org

Photography by Ji-Joon Song: a static site in `site/`, served at https://www.jijoonsong.org by GitHub Pages.
Photographs © Ji-Joon Song.

## Preview
    python3 -m http.server 8000 --directory site

## Publish
Commit and push to `main`. The workflow in `.github/workflows/pages.yml` deploys `site/`.

## Add or reorder gallery photos
Edit `galleries.json`, then run `python3 build_galleries.py`. Do not edit the gallery pages by hand.

Each photo needs `site/images/name-1000.jpg` and `name-2000.jpg` (long edge in pixels).
Remove location data before adding a photo: iPhone originals contain GPS coordinates, and
resizing with `sips` keeps them. In Preview: Tools > Show Inspector > GPS > Remove Location Info.

## Change a home page photo
In `site/index.html`, update `src`, `srcset` (with real widths), `width`, `height`, `alt`,
the caption, and `--ar` (width divided by height).
