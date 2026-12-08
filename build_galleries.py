#!/usr/bin/env python3
"""Write one page per gallery in galleries.json. Header and footer are copied from site/index.html."""
import json
import re
import struct
from pathlib import Path

ROOT = Path(__file__).parent
SITE = ROOT / "site"


def jpeg_size(path):
    data = path.read_bytes()
    i = 2
    while i < len(data):
        marker, length = data[i + 1], struct.unpack(">H", data[i + 2:i + 4])[0]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[i + 5:i + 9])
            return width, height
        i += 2 + length
    raise ValueError(f"no size found in {path}")


def figure(photo, index):
    name = photo["name"]
    w1, _ = jpeg_size(SITE / "images" / f"{name}-1000.jpg")
    w2, h2 = jpeg_size(SITE / "images" / f"{name}-2000.jpg")
    load = "" if index < 4 else ' loading="lazy"'
    caption = f"\n          <figcaption>{photo['caption']}</figcaption>" if photo["caption"] else ""
    return f"""        <figure style="--ar: {w2 / h2:.3f}">
          <a href="images/{name}-2000.jpg"><img src="images/{name}-1000.jpg" srcset="images/{name}-1000.jpg {w1}w, images/{name}-2000.jpg {w2}w"
               sizes="(max-width: 833px) 100vw, 480px" width="{w2}" height="{h2}" alt="{photo['alt']}"{load}></a>{caption}
        </figure>
"""


def main():
    index = (SITE / "index.html").read_text(encoding="utf-8")
    head = index[:index.index("<body>")]
    header = re.search(r'  <header class="global-nav">.*?</header>\n', index, re.S).group(0)
    header = header.replace('href="#top"', 'href="index.html"')
    footer = re.search(r"  <footer>.*?</footer>\n", index, re.S).group(0)
    contact = re.search(r'<a class="button small".*?</a>', index).group(0)

    for g in json.loads((ROOT / "galleries.json").read_text(encoding="utf-8")):
        page = f"{g['page']}.html"
        title_head = re.sub(r"<title>.*?</title>", f"<title>{g['title']} | Ji-Joon Song</title>", head)
        title_head = re.sub(r'(<meta name="description" content=")[^"]*', rf"\g<1>{g['title']}: photographs by Ji-Joon Song.", title_head)
        nav = header.replace(f'href="{page}"', f'href="{page}" aria-current="page"')
        figures = "".join(figure(p, i) for i, p in enumerate(g["photos"]))
        (SITE / page).write_text(f"""{title_head}<body>
{nav}
  <div class="sub-nav">
    <a class="category" href="index.html">Photography</a>
    {contact}
  </div>

  <main>
    <section class="tile {g['theme']}" aria-labelledby="title">
      <h1 id="title">{g['title']}</h1>
      <p class="lead">{g['lead']}</p>
      <div class="grid">
{figures}      </div>
    </section>
  </main>

{footer}</body>
</html>
""", encoding="utf-8")
        print(f"{page}: {len(g['photos'])} photos")


if __name__ == "__main__":
    main()
