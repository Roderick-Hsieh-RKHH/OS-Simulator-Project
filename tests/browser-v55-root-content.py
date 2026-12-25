from pathlib import Path
import re,os
from playwright.sync_api import sync_playwright
base=Path(__file__).resolve().parents[1]; html=(base/'index.html').read_text()
html=re.sub(r'<link rel="stylesheet" href="([^\"]+)">',lambda m:'<style>'+ (base/m[1]).read_text()+'</style>',html)
html=re.sub(r'<script src="([^\"]+)"></script>',lambda m:'<script>'+ (base/m[1]).read_text()+'</script>',html)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox']);page=b.new_page(viewport={'width':1440,'height':900},reduced_motion='reduce');errs=[];page.on('pageerror',lambda e:errs.append(str(e)));page.set_content(html);assert page.locator('#os-boot').is_visible();assert not page.locator('main').is_visible();assert not page.locator('html').evaluate("e=>e.classList.contains('os-cover-pending')");page.locator('#boot-enter').click();assert page.locator('main').is_visible();print('PASS standalone root content: cover, main entry',flush=True)
 page.locator('[data-boot-reopen]').click();assert page.locator('#os-boot').is_visible();page.locator('[data-boot-mode="learn"]').click();assert page.locator('#boot-label').inner_text()=='LEARN';page.locator('#boot-enter').click();assert page.locator('main').is_visible();assert not errs,errs;print('PASS standalone root content: reopen, module selection, no JS errors',flush=True);b.close()
