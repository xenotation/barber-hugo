#!/usr/bin/env python3
"""Build Hugo and write tag folders with the names the web server receives."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-url")
    parser.add_argument("--hugo", default=os.environ.get("HUGO_BIN", "hugo"))
    parser.add_argument("--destination", type=Path, default=ROOT / "dist")
    args = parser.parse_args()

    destination = args.destination.resolve()
    if destination != ROOT / "dist" and destination.exists() and any(destination.iterdir()):
        parser.error("Use an empty destination, or the project's dist directory.")
    destination.parent.mkdir(parents=True, exist_ok=True)
    command = [args.hugo, "--gc", "--minify"]
    if args.base_url:
        command += ["--baseURL", args.base_url]
    with tempfile.TemporaryDirectory(prefix=".hugo-", dir=destination.parent) as staging:
        output = Path(staging) / "site"
        subprocess.run(command + ["--destination", str(output)], cwd=ROOT, check=True)
        tags = output / "tag"
        if tags.exists():
            for folder in tags.iterdir():
                decoded = unquote(folder.name)
                if decoded == folder.name:
                    continue
                if decoded in (".", "..") or "/" in decoded or "\\" in decoded:
                    raise ValueError(f"Invalid topic path {folder.name}")
                folder.rename(folder.with_name(decoded))
        if destination.exists():
            shutil.rmtree(destination)
        output.rename(destination)


if __name__ == "__main__":
    main()
