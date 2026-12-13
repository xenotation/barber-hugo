"""Write newsletter HTML to copy into a mailing provider. Nothing is sent."""
import argparse
from pathlib import Path
from urllib.parse import urlparse

folder = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("site", help="Public URL of the Hugo build, including any project path")
args = parser.parse_args()
if urlparse(args.site).scheme != "https" or not urlparse(args.site).hostname:
    parser.error("Use a public HTTPS site URL.")
base = args.site.rstrip("/") + "/"
message = (folder / "issue.html").read_text(encoding="utf-8")
for folder_name in ("static", "assets"):
    message = message.replace('src="../' + folder_name + '/', 'src="' + base)
(folder / "send.html").write_text(message, encoding="utf-8")
print("Copy newsletter/send.html and replace {{unsubscribe_url}} with your provider’s unsubscribe tag.")
