#!/usr/bin/env python3
"""Check the static site entry point and its local assets."""

import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ASSET_LINKS = {"apple-touch-icon", "icon", "manifest", "modulepreload", "preload", "stylesheet"}
CSS_URL = re.compile(r"""url\(\s*(['"]?)(.*?)\1\s*\)""", re.IGNORECASE | re.DOTALL)


def css_assets(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.DOTALL)
    return [match[2].strip() for match in CSS_URL.finditer(css)]


class PageAssets(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []
        self.in_style = False

    def handle_starttag(self, tag, attrs):
        attributes = {name: value or "" for name, value in attrs}
        if tag == "style":
            self.in_style = True
        for name in ("src", "poster"):
            if attributes.get(name):
                self.urls.append(attributes[name])
        if (
            tag == "link"
            and attributes.get("href")
            and ASSET_LINKS.intersection(attributes.get("rel", "").lower().split())
        ):
            self.urls.append(attributes["href"])
        if "style" in attributes:
            self.urls.extend(css_assets(attributes["style"]))

    def handle_endtag(self, tag):
        if tag == "style":
            self.in_style = False

    def handle_data(self, data):
        if self.in_style:
            self.urls.extend(css_assets(data))


def missing_assets(root, page, addresses):
    for address in addresses:
        url = urlsplit(address)
        if url.scheme or url.netloc or not url.path:
            continue
        path = unquote(url.path)
        base = root if path.startswith("/") else page.parent
        asset = (base / path.lstrip("/")).resolve()
        if not asset.is_relative_to(root) or not asset.is_file():
            yield f"{page.relative_to(root)}: missing local asset {address!r}"


def main(root):
    if not (root / "index.html").is_file():
        print("Missing web root index.html", file=sys.stderr)
        return 1

    pages = sorted(root.rglob("*.html"))
    stylesheets = sorted(root.rglob("*.css"))
    errors = []
    for page in pages:
        parser = PageAssets()
        parser.feed(page.read_text(encoding="utf-8"))
        parser.close()
        errors.extend(missing_assets(root, page, parser.urls))
    for stylesheet in stylesheets:
        urls = css_assets(stylesheet.read_text(encoding="utf-8"))
        errors.extend(missing_assets(root, stylesheet, urls))

    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Checked site entry point and local assets in {len(pages)} HTML and {len(stylesheets)} CSS files.")
    return 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1]).resolve()))
