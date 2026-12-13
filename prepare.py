"""Install the archive in an ephemeral build checkout, preserving editable overrides."""
from pathlib import Path
import concurrent.futures, hashlib, json, subprocess, urllib.parse, zipfile

with zipfile.ZipFile("barber-source.zip") as source:
    for name in source.namelist():
        if name.endswith((".woff2", ".png", ".ico")) and not Path(name).exists():
            source.extract(name)

def restore(row):
    rev, path, digest = row
    dest = Path('assets') / path
    if dest.exists():
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    url = 'https://raw.githubusercontent.com/xenotation/newdegen/'+rev+'/'+urllib.parse.quote(path)
    subprocess.run(['curl','-fsSL','--retry','4',url,'-o',str(dest)],check=True)
    if hashlib.sha256(dest.read_bytes()).hexdigest()!=digest:
        raise ValueError(path)

with concurrent.futures.ThreadPoolExecutor(5) as pool:
    list(pool.map(restore,json.loads(Path('images.json').read_text())))

# Keep the register directly editable from the GitHub file list.
Path('content/terms.md').write_bytes(Path('terms.md').read_bytes())
