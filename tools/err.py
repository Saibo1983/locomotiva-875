"""Apre index.html con Chromium (WebGL software) e stampa gli errori di pagina. [] = nessun errore."""
import os,sys
from playwright.sync_api import sync_playwright
P=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','index.html'))
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-angle=swiftshader","--enable-unsafe-swiftshader"])
    g=b.new_page(); e=[]; g.on('pageerror',lambda x:e.append(str(x)+'\n'+str(x.stack)))
    g.goto('file://'+P); g.wait_for_timeout(2000); print(e)
