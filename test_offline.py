from pathlib import Path
import threading,http.server,functools
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(p)))
threading.Thread(target=server.serve_forever,daemon=True).start()
with sync_playwright() as pl:
 b=pl.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);ctx=b.new_context(viewport={'width':393,'height':852});page=ctx.new_page();page.set_default_timeout(5000);page.goto(f'http://127.0.0.1:{server.server_port}/index.html');page.wait_for_function('navigator.serviceWorker.controller !== null',timeout=8000);ctx.set_offline(True);page.reload();assert page.get_by_text('0.77%',exact=True).first.is_visible();page.locator('[data-model=B]').first.click();assert page.locator('[data-sub="Monthly assessment"]').is_visible();print('PASS localhost service-worker cache and offline navigation (Chromium)');b.close()
server.shutdown()
