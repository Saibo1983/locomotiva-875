"""Render di prova. Uso: python3 tools/render.py out.png yaw pit zoom X Y
yaw=pi: vista dal lato DESTRO (davanti a destra); yaw=0: lato SINISTRO. zoom piu' grande = piu' lontano.
X,Y = punto da centrare in coordinate MONDO (x negativo = davanti, y = quota)."""
import os,sys,math
from playwright.sync_api import sync_playwright
P=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','index.html'))
out=sys.argv[1]; yaw,pit,zoom,X,Y=map(float,sys.argv[2:7])
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-angle=swiftshader","--enable-unsafe-swiftshader"])
    g=b.new_page(viewport={'width':1117,'height':919})
    g.goto('file://'+P); g.wait_for_timeout(2500)
    g.evaluate(f"yaw={yaw};pit={pit};zoom={zoom};pan=[{X}*Math.cos({yaw}),{Y-430}];dirty=true")
    g.wait_for_timeout(700); g.screenshot(path=out)
