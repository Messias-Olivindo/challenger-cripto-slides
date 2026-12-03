# Gera index.html a partir de project/deck.json + project/slides/*.html.
# Rodar da raiz do repo: python3 tools/build.py [deck.json saida.html]
# Sem argumentos: project/deck.json -> index.html.
import json, re, pathlib, sys

root = pathlib.Path(__file__).resolve().parent.parent
deck_path = sys.argv[1] if len(sys.argv) > 1 else "project/deck.json"
out_name = sys.argv[2] if len(sys.argv) > 2 else "index.html"
deck = json.loads((root / deck_path).read_text())

ICONS = {
    "CheckCircle": '<circle cx="12" cy="12" r="9.5"/><path d="M7.5 12.5l3 3 6-6.5"/>',
    "Lock": '<rect x="4.5" y="10.5" width="15" height="10" rx="1.5"/><path d="M8 10.5V7a4 4 0 0 1 8 0v3.5"/>',
}

def icon(m):
    name, style = m.group(1), m.group(2)
    body = ICONS[name]  # KeyError de propósito: ícone novo precisa entrar aqui
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="{style};flex:none">{body}</svg>')

BLOBS = json.loads((root / "tools/blobs.json").read_text())  # id do asset no artifact -> arquivo em media/

def clip(m):
    still, vid, alt, style = m.groups()
    return (f'<video src="media/{BLOBS[vid]}" poster="media/{BLOBS[still]}" aria-label="{alt}" '
            f'autoplay muted loop playsinline preload="metadata" style="{style}"></video>')

def shape(m):
    kind, style = m.group(1), m.group(2)
    cls = {"arrow-right": "shp-arrow", "line": "shp-line"}[kind]
    return f'<div class="{cls}" style="{style};flex:none"></div>'

slides = []
for sid in deck["order"]:
    html = (root / f"project/slides/{sid}.html").read_text()
    html = re.sub(r'<x-icon name="([^"]+)" style="([^"]*)"></x-icon>', icon, html)
    html = re.sub(r'<x-shape kind="([^"]+)" style="([^"]*)"></x-shape>', shape, html)
    html = re.sub(r'<img src="/_blob/(\w+)" data-video="/_blob/(\w+)" alt="([^"]*)" style="([^"]*)">', clip, html)
    assert "_blob" not in html, f"asset sem arquivo local em {sid}: incluir em tools/blobs.json"
    assert "<x-" not in html, f"elemento x- sem tradução em {sid}"
    slides.append(html.strip())

tpl = (root / "tools/index.tpl.html").read_text()
out = tpl.replace("{{TITLE}}", deck["title"]).replace("{{SLIDES}}", "\n".join(slides))
(root / out_name).write_text(out)
print(f"{out_name}: {len(slides)} slides")
