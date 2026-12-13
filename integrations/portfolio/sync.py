#!/usr/bin/env python3
"""Create a blog announcement for each new exhibition in the portfolio feed."""
import argparse
from datetime import date, datetime, timezone
from email.utils import parsedate_to_datetime
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import tempfile
from urllib.parse import urlsplit
from urllib.request import urlopen
from xml.etree import ElementTree

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
FEED_URL = "https://newdegeneration.xyz/bg/work/index.xml"


class PortfolioPage(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.meta = {}
        self.nodes = []
        self.json_ld = None
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "meta" and "content" in attrs:
            self.meta[attrs.get("property") or attrs.get("name")] = attrs["content"]
        if tag == "script" and attrs.get("type") == "application/ld+json":
            self.json_ld = []

    def handle_data(self, data):
        if self.json_ld is not None:
            self.json_ld.append(data)

    def handle_endtag(self, tag):
        if tag != "script" or self.json_ld is None:
            return
        raw = "".join(self.json_ld)
        self.json_ld = None
        try:
            structured = json.loads(raw)
        except json.JSONDecodeError:
            return
        if isinstance(structured, dict):
            self.nodes.extend(structured.get("@graph", [structured]))
        elif isinstance(structured, list):
            self.nodes.extend(structured)

    def exhibition(self):
        for node in self.nodes:
            if not isinstance(node, dict):
                continue
            types = node.get("@type", [])
            if types == "ExhibitionEvent" or isinstance(types, list) and "ExhibitionEvent" in types:
                return node
        return None


def download(url):
    with urlopen(url, timeout=20) as response:
        return response.read()


def date_label(value):
    if not value:
        return ""
    return date.fromisoformat(value[:10]).strftime("%d.%m.%Y")


def markdown_text(value):
    return re.sub(r"([\\\x60*_{}\[\]<>])", r"\\\1", " ".join(value.split()))


def announcement(item, url, slug, page, event):
    title = item.findtext("title", default=slug)
    date_published = parsedate_to_datetime(item.findtext("pubDate"))
    start = date_label(event.get("startDate"))
    end = date_label(event.get("endDate"))
    dates = f"{start} – {end}" if start and end and start != end else start
    location = event.get("location") or {}
    if isinstance(location, list):
        location = location[0] if location else {}
    if isinstance(location, dict):
        place = location.get("name")
        address = location.get("address")
        city = address.get("addressLocality") if isinstance(address, dict) else None
        venue = ", ".join(part for part in (place, city) if part)
    else:
        venue = str(location)
    description = " · ".join(part for part in (event.get("name") or title, venue, dates) if part)

    front = {
        "title": title,
        "date": min(date_published, datetime.now(timezone.utc)).isoformat(),
        "url": f"/exhibitions/{slug}.html",
        "description": description,
        "tags": ["изложби"],
        "portfolioUrl": url,
        "exhibitionId": event.get("@id") or url,
    }
    image = page.meta.get("og:image", "")
    if urlsplit(image).scheme == "https" and page.meta.get("og:image:alt"):
        cover = {"src": image, "alt": page.meta["og:image:alt"]}
        for key in ("width", "height"):
            number = page.meta.get(f"og:image:{key}", "")
            if number.isdigit():
                cover[key] = int(number)
        front["cover"] = cover

    body = f"{markdown_text(description)}\n\n[Подробности и изображения в портфолиото]({url})\n"
    return json.dumps(front, ensure_ascii=False, indent=2) + "\n\n" + body


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--slug", help="Generate a named exhibition for testing, including existing entries.")
    parser.add_argument("--content-dir", type=Path, default=ROOT / "content/posts/portfolio")
    args = parser.parse_args()

    baseline = set(json.loads((HERE / "existing-slugs.json").read_text(encoding="utf-8")))
    feed = ElementTree.fromstring(download(FEED_URL))
    for item in feed.findall("./channel/item"):
        url = item.findtext("link", default="")
        parsed = urlsplit(url)
        match = re.fullmatch(r"/bg/work/([a-z0-9-]+)/", parsed.path)
        if parsed.scheme != "https" or parsed.netloc != "newdegeneration.xyz" or not match:
            continue
        slug = match[1]
        if (args.slug and args.slug != slug) or (not args.slug and slug in baseline):
            continue
        destination = args.content_dir / slug / "index.md"
        if destination.exists():
            continue
        page = PortfolioPage(download(url).decode("utf-8"))
        event = page.exhibition()
        if not event:
            continue
        destination.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=destination.parent, mode="w", encoding="utf-8", delete=False) as temp:
            temp.write(announcement(item, url, slug, page, event))
        Path(temp.name).replace(destination)
        print(f"Added {destination}")


if __name__ == "__main__":
    main()
