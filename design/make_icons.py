# Builds icons.html: the flowreel icon set (24px grid, line icons) on one page, light and dark.
# Run: python3 design/make_icons.py
import math
import pathlib

# Each icon is drawn on a 24x24 grid with lines only (no fills, except small dots),
# so it takes the colour of the text around it.
def pol(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy + r * math.sin(a)

def gear():
    ticks = "".join(
        f'<path d="M{pol(12,12,6.5,d)[0]:.2f} {pol(12,12,6.5,d)[1]:.2f}L{pol(12,12,9,d)[0]:.2f} {pol(12,12,9,d)[1]:.2f}"/>'
        for d in range(0, 360, 45))
    return '<circle cx="12" cy="12" r="6.5"/><circle cx="12" cy="12" r="2.5"/>' + ticks

def chip():
    pins = []
    for v in (9, 12, 15):
        pins += [f"M{v} 6V3", f"M{v} 18v3", f"M6 {v}H3", f"M18 {v}h3"]
    return '<rect x="6" y="6" width="12" height="12" rx="1.5"/><rect x="9.5" y="9.5" width="5" height="5" rx=".5"/>' + f'<path d="{" ".join(pins)}"/>'

def broadcast():
    arcs = []
    for r in (5, 8.5):
        for side in (1, -1):
            a = pol(12, 12, r, 180 - 45 if side < 0 else -45)
            b = pol(12, 12, r, 180 + 45 if side < 0 else 45)
            sweep = 0 if side < 0 else 1
            arcs.append(f"M{a[0]:.2f} {a[1]:.2f}A{r} {r} 0 0 {sweep} {b[0]:.2f} {b[1]:.2f}")
    return '<circle cx="12" cy="12" r="1.8" class="dot"/>' + f'<path d="{" ".join(arcs)}"/>'

def bricks():
    rows = [5, 9.67, 14.33, 19]
    p = ['<rect x="3" y="5" width="18" height="14" rx="1"/>', f'<path d="M3 {rows[1]:.2f}h18M3 {rows[2]:.2f}h18"/>']
    p.append(f'<path d="M9 5v{rows[1]-5:.2f}M15 5v{rows[1]-5:.2f}M12 {rows[1]:.2f}v{rows[2]-rows[1]:.2f}M6 {rows[1]:.2f}v{rows[2]-rows[1]:.2f}M18 {rows[1]:.2f}v{rows[2]-rows[1]:.2f}M9 {rows[2]:.2f}v{19-rows[2]:.2f}M15 {rows[2]:.2f}v{19-rows[2]:.2f}"/>')
    return "".join(p)

def waves():
    return "".join(f'<path d="M3 {y}c3-2.2 6 2.2 9 0s6-2.2 9 0"/>' for y in (7, 12, 17))

ICONS = [
  # (category, name, star, svg)
  ("People and devices", "user", True, '<circle cx="12" cy="8" r="3.5"/><path d="M5 20c0-3.9 3.1-7 7-7s7 3.1 7 7"/>'),
  ("People and devices", "laptop", True, '<rect x="5" y="5" width="14" height="10" rx="1"/><path d="M3 19h18l-1.6-4H4.6z"/>'),
  ("People and devices", "phone", True, '<rect x="7" y="2.5" width="10" height="19" rx="2"/><path d="M11 18.5h2"/>'),
  ("People and devices", "browser", False, '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18"/><circle cx="6" cy="6.5" r=".7" class="dot"/><circle cx="8.5" cy="6.5" r=".7" class="dot"/>'),
  ("People and devices", "monitor", False, '<rect x="3" y="4" width="18" height="12" rx="1.5"/><path d="M12 16v4M8.5 20h7"/>'),

  ("Compute", "server", True, '<rect x="4" y="4" width="16" height="7" rx="1.5"/><rect x="4" y="13" width="16" height="7" rx="1.5"/><circle cx="7.5" cy="7.5" r=".8" class="dot"/><circle cx="7.5" cy="16.5" r=".8" class="dot"/><path d="M12 7.5h4.5M12 16.5h4.5"/>'),
  ("Compute", "container", False, '<path d="M3 8l2-2h14l2 2"/><rect x="3" y="8" width="18" height="11" rx="1"/><path d="M7.5 10.5v6M12 10.5v6M16.5 10.5v6"/>'),
  ("Compute", "cluster", False, '<path d="M12 3l7.8 4.5v9L12 21l-7.8-4.5v-9z"/><circle cx="12" cy="12" r="2.5"/>'),
  ("Compute", "function", False, '<path d="M8 4h1.5c.6 0 1.1.3 1.3.9L16.5 20H19M11.6 10.5 6 20"/>'),
  ("Compute", "worker", False, gear()),
  ("Compute", "gpu", False, chip()),

  ("Storage and data", "database", True, '<ellipse cx="12" cy="6" rx="7" ry="2.5"/><path d="M5 6v12c0 1.4 3.1 2.5 7 2.5s7-1.1 7-2.5V6M5 12c0 1.4 3.1 2.5 7 2.5s7-1.1 7-2.5"/>'),
  ("Storage and data", "disk", True, '<rect x="3" y="8" width="18" height="8" rx="2"/><path d="M6 12h7"/><circle cx="17" cy="12" r=".9" class="dot"/>'),
  ("Storage and data", "file", True, '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>'),
  ("Storage and data", "folder", True, '<path d="M3 7a1 1 0 0 1 1-1h5l2 2h9a1 1 0 0 1 1 1v9a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1z"/>'),
  ("Storage and data", "bucket", False, '<ellipse cx="12" cy="6" rx="8" ry="2"/><path d="M4 6l2 13c.2 1 2.8 2 6 2s5.8-1 6-2l2-13"/>'),
  ("Storage and data", "cache", False, '<path d="M13 2 5 14h6l-1 8 8-12h-6z"/>'),
  ("Storage and data", "archive", False, '<rect x="3" y="4" width="18" height="5" rx="1"/><path d="M5 9v10a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V9M10 13h4"/>'),

  ("Messaging", "queue", True, '<rect x="2.5" y="6.5" width="19" height="11" rx="3"/><path d="M8.5 6.5v11M14.5 6.5v11"/><path d="M17.5 12h1.5"/>'),
  ("Messaging", "stream", False, waves()),
  ("Messaging", "event bus", False, broadcast()),
  ("Messaging", "mail", False, '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3.5 6.5 12 13l8.5-6.5"/>'),
  ("Messaging", "webhook", False, '<circle cx="12" cy="4.8" r="2.6"/><circle cx="4.6" cy="18" r="2.6"/><circle cx="19.4" cy="18" r="2.6"/><path d="M10.7 7.1 6 15.6M13.3 7.1l4.8 8.5M7.2 18h9.6"/>'),

  ("Network", "cloud", True, '<path d="M7 18h10a4 4 0 0 0 .5-7.97A6 6 0 0 0 6.2 9.1 4.5 4.5 0 0 0 7 18z"/>'),
  ("Network", "load balancer", True, '<circle cx="5" cy="12" r="2"/><circle cx="19" cy="5" r="2"/><circle cx="19" cy="12" r="2"/><circle cx="19" cy="19" r="2"/><path d="M7 12h10M6.6 10.8 17.3 6M6.6 13.2 17.3 18"/>'),
  ("Network", "gateway", False, '<path d="M5 21V9a7 7 0 0 1 14 0v12M3 21h18M8.5 15h7M12.5 12l3 3-3 3"/>'),
  ("Network", "router", False, '<rect x="3" y="13" width="18" height="7" rx="1.5"/><circle cx="7" cy="16.5" r=".8" class="dot"/><circle cx="10" cy="16.5" r=".8" class="dot"/><path d="M8 13 6 5M16 13l2-8"/>'),
  ("Network", "firewall", False, bricks()),
  ("Network", "globe", False, '<circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><path d="M3 12h18M4.6 7.5h14.8M4.6 16.5h14.8"/>'),

  ("Security", "lock", True, '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/><circle cx="12" cy="15.8" r="1.1" class="dot"/>'),
  ("Security", "key", False, '<circle cx="8" cy="16" r="4"/><path d="M11 13l9-9M16.5 7.5l2.2 2.2M14 10l1.8 1.8"/>'),
  ("Security", "shield", False, '<path d="M12 3l7 3v5c0 5-3 8.5-7 10-4-1.5-7-5-7-10V6z"/>'),
  ("Security", "certificate", False, '<rect x="3" y="4" width="14" height="12" rx="1"/><path d="M6 8h8M6 11h5"/><circle cx="16.5" cy="15" r="3"/><path d="M15 17.6 14.5 21l2-1 2 1-.5-3.4"/>'),

  ("Operations", "clock", False, '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'),
  ("Operations", "logs", False, '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 9l2.5 2.5L7 14M12 14h5"/>'),
  ("Operations", "metrics", False, '<path d="M4 4v16h16M8 15l3-4 3 2 4-6"/>'),
  ("Operations", "alert", False, '<path d="M6 16v-5a6 6 0 0 1 12 0v5l1.5 2h-15z"/><path d="M10 20.5a2 2 0 0 0 4 0"/>'),
  ("Operations", "git", False, '<circle cx="6" cy="5" r="2"/><circle cx="6" cy="19" r="2"/><circle cx="18" cy="7" r="2"/><path d="M6 7v10M18 9v1a4 4 0 0 1-4 4H9a3 3 0 0 0-3 3"/>'),
]

def svg(inner, size):
    return (f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" stroke="currentColor" '
            f'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{inner}</svg>')

cards = []
current = None
for cat, name, star, inner in ICONS:
    if cat != current:
        if current is not None:
            cards.append("</div></section>")
        cards.append(f'<section><h2>{cat}</h2><div class="grid">')
        current = cat
    cards.append(f'<figure class="card{" star" if star else ""}"><div class="glyph">{svg(inner, 40)}</div>'
                 f'<figcaption>{name}{"<span class=badge>first batch</span>" if star else ""}</figcaption></figure>')
cards.append("</div></section>")

lookup = {name: inner for _, name, _, inner in ICONS}
# a small flow drawn as flowreel-style blocks, to judge the icons at real size
samples = [("user", "User"), ("laptop", "Laptop"), ("load balancer", "Load balancer"), ("server", "API server"),
           ("database", "Postgres"), ("queue", "Jobs queue"), ("cache", "Redis"), ("bucket", "Model store")]
above = "".join(f'<div class="block above">{svg(lookup[i], 22)}<span>{label}</span></div>' for i, label in samples)
beside = "".join(f'<div class="block beside">{svg(lookup[i], 18)}<span>{label}</span></div>' for i, label in samples)

html = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>flowreel icons</title>
<style>
:root {{ --bg:#f6f6f3; --fill:#ffffff; --edge:#c8cdd6; --text:#1e232d; --muted:#6b7280; --accent:#d97706; }}
:root[data-theme="dark"] {{ --bg:#0b0e14; --fill:#181d27; --edge:#3a4355; --text:#e2e8f0; --muted:#8a93a6; --accent:#fbbf24; }}
* {{ box-sizing:border-box; }}
body {{ margin:0; background:var(--bg); color:var(--text); font:14px/1.45 Inter,"Segoe UI","Helvetica Neue","DejaVu Sans",system-ui,sans-serif; }}
main {{ max-width:1080px; margin:0 auto; padding:28px 16px 48px; }}
header {{ display:flex; flex-wrap:wrap; align-items:baseline; gap:8px 16px; margin-bottom:6px; }}
h1 {{ font-size:20px; margin:0; font-weight:600; }}
.lede {{ color:var(--muted); margin:0 0 22px; max-width:70ch; }}
button {{ margin-left:auto; font:inherit; color:var(--text); background:var(--fill); border:1px solid var(--edge); border-radius:8px; padding:6px 12px; cursor:pointer; }}
h2 {{ font-size:12px; letter-spacing:.06em; text-transform:uppercase; color:var(--muted); font-weight:600; margin:26px 0 10px; }}
.grid {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(132px,1fr)); gap:10px; }}
.card {{ margin:0; background:var(--fill); border:1px solid var(--edge); border-radius:8px; padding:16px 8px 12px; display:flex; flex-direction:column; align-items:center; gap:10px; }}
.card.star {{ border-color:var(--accent); }}
.glyph {{ color:var(--text); }}
.dot {{ fill:currentColor; stroke:none; }}
figcaption {{ display:flex; flex-direction:column; align-items:center; gap:4px; font-weight:500; }}
.badge {{ font-size:11px; font-weight:500; color:var(--accent); }}
.rows {{ display:flex; flex-wrap:wrap; gap:10px; }}
.block {{ background:var(--fill); border:1px solid var(--edge); border-radius:6px; color:var(--text); font-weight:500; display:flex; align-items:center; justify-content:center; }}
.block.above {{ flex-direction:column; gap:6px; width:124px; height:72px; }}
.block.beside {{ gap:8px; height:56px; padding:0 14px; min-width:124px; }}
.note {{ color:var(--muted); font-size:13px; margin:6px 0 0; }}
</style></head>
<body><main>
<header><h1>flowreel icons</h1><span class="lede" style="margin:0">{len(ICONS)} icons, drawn on a 24px grid with 1.6px lines</span>
<button id="theme" type="button">Dark theme</button></header>
<p class="lede">Each icon is outlines only and takes the colour of its text, so it works on both themes and with any block colour. The amber cards are the suggested first batch.</p>
{"".join(cards)}
<section><h2>Inside a block: icon above the label</h2><div class="rows">{above}</div>
<p class="note">Blocks get taller (56px to 72px); the label stays centred.</p></section>
<section><h2>Inside a block: icon beside the label</h2><div class="rows">{beside}</div>
<p class="note">Blocks keep their height and get wider instead.</p></section>
</main>
<script>
const root = document.documentElement, b = document.getElementById("theme");
let saved = null; try {{ saved = localStorage.getItem("theme"); }} catch (e) {{}}
const set = (t) => {{ root.dataset.theme = t; b.textContent = t === "dark" ? "Light theme" : "Dark theme"; try {{ localStorage.setItem("theme", t); }} catch (e) {{}} }};
set(saved || "light");
b.onclick = () => set(root.dataset.theme === "dark" ? "light" : "dark");
</script>
</body></html>
"""
open(pathlib.Path(__file__).with_name("icons.html"), "w").write(html)
print(len(ICONS), "icons written")
