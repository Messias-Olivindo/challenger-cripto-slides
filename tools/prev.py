# monta páginas 2x2 com os slides (fragments visíveis) e tira screenshot com chrome headless
import sys,os,subprocess,json
order=sys.argv[1].split(",")
out="prev"; os.makedirs(out,exist_ok=True)
css=open("project/deck.css").read()
chrome=os.path.expanduser("~/Library/Caches/ms-playwright/chromium_headless_shell-1243/chrome-headless-shell-mac-arm64/chrome-headless-shell")
extra="""body{margin:0;background:#444;width:1920px;height:1080px;display:grid;grid-template-columns:960px 960px;grid-template-rows:540px 540px;overflow:hidden}
.cell{width:960px;height:540px;overflow:hidden;position:relative;outline:1px solid #f0f}
.cell>section{zoom:.5;width:1920px;height:1080px;position:relative;overflow:hidden}
.fragment{opacity:1!important;transform:none!important}
.rise,.fadein,.popin,.tk,.lk,.er,.mesh{animation:none!important}
aside{display:none}
x-icon,x-shape{display:inline-block;background-color:#1b98e0;min-width:20px;min-height:10px}
"""
for p in range(0,len(order),4):
    ids=order[p:p+4]
    html="<!doctype html><meta charset=utf-8><style>"+css+extra+"</style><body>"+"".join('<div class="cell">'+open(f"project/slides/{i}.html").read()+"</div>" for i in ids)
    f=f"{out}/p{p//4:02d}.html"; open(f,"w").write(html)
    subprocess.run([chrome,"--headless","--screenshot="+os.path.abspath(f"{out}/p{p//4:02d}.png"),"--window-size=1920,1080","--hide-scrollbars","file://"+os.path.abspath(f)],capture_output=True,timeout=60)
    print(f, ids)
