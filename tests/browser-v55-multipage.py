from pathlib import Path
from playwright.sync_api import sync_playwright
import mimetypes, os
base=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox']);page=b.new_page(viewport={'width':1440,'height':900},reduced_motion='reduce');errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 def route(r):
  path=r.request.url.split('https://os-lab.test/OS-Simulator-Project/',1)[-1].split('?',1)[0] or 'index.html'; f=base/path
  if f.is_file():r.fulfill(status=200,content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream',body=f.read_bytes())
  else:r.fulfill(status=404,body='Not found')
 page.route('https://os-lab.test/OS-Simulator-Project/**',route);url='https://os-lab.test/OS-Simulator-Project/index.html';page.goto(url);assert page.locator('#os-boot').is_visible();assert not page.locator('main').is_visible();page.locator('#boot-enter').click();assert page.locator('main').is_visible();print('PASS multipage root cover and enter',flush=True)
 page.locator('[data-boot-reopen]').click();page.locator('[data-boot-mode="sync"]').click();page.locator('#boot-module').click();page.locator('#lost').wait_for();assert page.url.endswith('/task2/index.html');print('PASS multipage direct route, project subpath',flush=True)
 page.goto(url);assert page.locator('#os-boot').is_hidden();assert page.locator('main').is_visible();assert not errors,errors;print('PASS return home without repeated cover and no JS errors',flush=True);b.close()
