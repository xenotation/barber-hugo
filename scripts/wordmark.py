"""Turn the original block characters into fixed grid cells, independent of OS fonts."""
from pathlib import Path
from collections import defaultdict

theme = Path(__file__).resolve().parents[1] / "themes" / "barber-hugo"
rows = (theme / "assets/wordmark.txt").read_text(encoding="utf-8").splitlines()
paths = defaultdict(list)
for row, line in enumerate(rows):
    for col, cell in enumerate(line):
        if cell == " ":
            continue
        x = col * 10 + (5 if cell == "▐" else 0)
        y = row * 17 + (8 if cell == "▄" else 0)
        w = 5 if cell in "▌▐" else 10
        h = 9 if cell in "▀▄" else 17
        opacity = {"▓": ".77", "▒": ".5", "░": ".27"}.get(cell, "1")
        paths[opacity].append(f"M{x} {y}h{w}v{h}h-{w}Z")
width, height = max(map(len, rows)) * 10, len(rows) * 17
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" fill="#eeffff">',
       "<title>NEWDEGEN</title>"]
for opacity, commands in paths.items():
    svg.append(f'<path opacity="{opacity}" d="{"".join(commands)}"/>')
svg.append("</svg>")
(theme / "static/wordmark.svg").write_text("\n".join(svg)+"\n", encoding="utf-8")
