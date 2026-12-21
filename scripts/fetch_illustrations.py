#!/usr/bin/env python3
"""Download the generated illustrations and store them as optimised WebP files.

Run by .github/workflows/fetch-assets.yml (the source CDN is not reachable from
every environment). Each entry: (source url, output name, target width).
"""
import io
import os
import urllib.request

from PIL import Image

CDN = "https://d8j0ntlcm91z4.cloudfront.net/user_3Ih5RksuIE9koNwGBrvsdqW8kld/"
OUT = os.path.join(os.path.dirname(__file__), "..", "images", "illustrations")

ASSETS = [
    # Claridelta project cover candidates (1536 x 1024 originals, 3:2)
    ("hf_20261221_133725_1ff4e043-1b41-42fb-abd9-3c2ae637f5e7.png", "claridelta-a.webp", 1024),
    ("hf_20261221_133726_a9143502-815c-4aaa-8005-a78ff09a3351.png", "claridelta-b.webp", 1024),
]


def main():
    os.makedirs(OUT, exist_ok=True)
    cache = {}
    for name, out, width in ASSETS:
        if name not in cache:
            with urllib.request.urlopen(CDN + name, timeout=60) as r:
                cache[name] = r.read()
        im = Image.open(io.BytesIO(cache[name])).convert("RGB")
        if im.width > width:
            im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
        path = os.path.join(OUT, out)
        im.save(path, "WEBP", quality=82, method=6)
        corner = "#%02x%02x%02x" % im.getpixel((6, 6))
        print(f"{out}: {im.width}x{im.height} {os.path.getsize(path)} bytes bg={corner}")


if __name__ == "__main__":
    main()
