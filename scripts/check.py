"""Verify the rendered archive under a root or a GitHub Pages project path."""
import argparse
from html.parser import HTMLParser
import json
from pathlib import Path
from urllib.parse import urljoin, urlsplit, unquote
from xml.etree import ElementTree

root = Path(__file__).resolve().parents[1] / "dist"


class Document(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links = []
        self.ids = set()
        self.canonicals = []
        self.h1 = 0
        self.schema = False
        self.redirect = False
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, name, attributes):
        attrs = dict(attributes)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if name == "meta" and attrs.get("http-equiv", "").lower() == "refresh":
            self.redirect = True
        if name == "h1":
            self.h1 += 1
        if name == "link" and attrs.get("rel") == "canonical":
            self.canonicals.append(attrs["href"])
        if name == "script" and attrs.get("type") == "application/ld+json":
            self.schema = True
        if name == "img" and not attrs.get("alt") and "aria-hidden" not in attrs:
            raise ValueError(f'Missing image description for {attrs.get("src")}')
        for attr in ("src", "href"):
            if attrs.get(attr):
                self.links.append(attrs[attr])
        for option in attrs.get("srcset", "").split(","):
            if option.strip():
                self.links.append(option.strip().split()[0])

    def handle_data(self, data):
        if self.schema:
            json.loads(data)
            self.schema = False


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", required=True)
    args = parser.parse_args()
    base = args.base_url.rstrip("/") + "/"
    host = urlsplit(base)
    errors = set()
    pages = 0
    for p in root.rglob("*.html"):
        if p == root / "admin/index.html":
            if "noindex" not in p.read_text():
                errors.add("CMS must be excluded from indexing")
            continue
        doc = Document(p)
        if doc.redirect:
            continue
        pages += 1
        source = urljoin(base, p.relative_to(root).as_posix())
        if len(doc.canonicals) != 1 or doc.h1 != 1:
            errors.add(f"{p.name} needs one canonical and one main heading")
        for value in doc.links:
            target = urlsplit(urljoin(source, value))
            if value.startswith("#") and len(value) > 1 and unquote(value[1:]) not in doc.ids:
                errors.add(f"Missing anchor {source} {value}")
            if target.netloc != host.netloc or target.scheme not in ("http", "https"):
                continue
            if not target.path.startswith(host.path):
                errors.add(f"Outside the project path: {value}")
                continue
            dest = root / unquote(target.path.removeprefix(host.path))
            if dest.is_dir():
                dest = dest / "index.html"
            if not (dest.is_file() or Path(f"{dest}.html").is_file()):
                errors.add(f"Broken local link {value}")
    feed = ElementTree.parse(root / "feed.xml")
    ElementTree.parse(root / "sitemap.xml")
    if not pages or not feed.findall("./channel/item"):
        errors.add("Empty blog or feed")
    if errors:
        raise SystemExit("\n".join(sorted(errors)))
    print(f"Checked {pages} pages, the RSS feed and the sitemap.")


if __name__ == "__main__":
    main()
