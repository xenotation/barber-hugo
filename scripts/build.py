"""Build for GitHub Pages or Netlify, preserving legacy tag URLs."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
from urllib.parse import unquote

args = argparse.ArgumentParser()
args.add_argument("--hugo", default=os.environ.get("HUGO_BIN", "hugo"))
args.add_argument("--base-url")
options = args.parse_args()
os.chdir(Path(__file__).resolve().parents[1])
url = options.base_url

if os.getenv("NETLIFY") == "true":
    production = os.getenv("CONTEXT") == "production"
    primary = "https://blog.newdegeneration.xyz/"
    url = os.environ["URL" if production else "DEPLOY_PRIME_URL"].rstrip("/") + "/"
    os.environ.update(
        HUGO_PARAMS_PRIMARYORIGIN=primary,
        HUGO_PARAMS_INDEXABLE=str(production and url == primary).lower(),
        HUGO_PARAMS_SIGNUP_NETLIFY="true",
    )

command = [options.hugo, "--gc", "--minify", "--cleanDestinationDir", "-d", "dist"]
if url:
    command.extend(["--baseURL", url])
subprocess.run(command, check=True)

# Hugo writes literal %20 in legacy tag folders. Servers decode the path first.
for folder in Path("dist/tag").glob("*%*"):
    decoded = unquote(folder.name)
    if decoded != folder.name:
        if decoded in (".", "..") or "/" in decoded or "\\" in decoded:
            raise ValueError(f"Invalid tag path {decoded}")
        folder.rename(folder.with_name(decoded))

if os.getenv("NETLIFY") == "true":
    subprocess.run([sys.executable, "scripts/check.py", "--base-url", url], check=True)
