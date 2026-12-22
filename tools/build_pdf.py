"""Genera resumen.pdf desde tools/resumen.html y falla si no cabe en una página."""
import asyncio, os, sys
from playwright.async_api import async_playwright
from pypdf import PdfReader
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page()
    await pg.goto('file://'+os.path.join(root,'tools','resumen.html'));await pg.wait_for_timeout(300)
    await pg.pdf(path=os.path.join(root,'resumen.pdf'),format='A4',print_background=True)
    await b.close()
asyncio.run(m())
n=len(PdfReader(os.path.join(root,'resumen.pdf')).pages)
print('páginas:',n); sys.exit(0 if n==1 else 1)
