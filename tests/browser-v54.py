from pathlib import Path
from playwright.sync_api import sync_playwright
base=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(viewport={'width':1440,'height':1000}); errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content((base/'OS-Lab-Offline.html').read_text());f=page.frame_locator('#viewer');h=f.locator('#holo');h.wait_for();f.locator('#holo-replay').click();assert 'INITIALIZING' in f.locator('#holo-status').inner_text();page.wait_for_timeout(1300);assert f.locator('#holo-status').inner_text()=='ONLINE';assert h.evaluate('(e)=>e.getAnimations({subtree:true}).length')==0;print('PASS finite boot, zero remaining hologram animations',flush=True)
 page.screenshot(path='/mnt/data/OS-Lab-V5.4-Preview.png')
 for key,route,label in [('cpu','task1/index.html','CPU'),('sync','task2/index.html','THREAD'),('memory','task3/index.html','RAM'),('code','code/index.html','CODE')]:
  f.locator(f'[data-holo="{key}"]').click();assert f.locator('#holo-label').inner_text()==label;assert f.locator('#holo-enter').get_attribute('data-route')==route;print('PASS module '+key,flush=True)
 f.locator('#holo-enter').click();f.locator('#example').wait_for();print('PASS real module navigation',flush=True)
 page.locator('[data-path="index.html"]').click();h.wait_for();f.locator('#holo-motion').click();f.locator('#holo-replay').click();assert h.evaluate('(e)=>e.getAnimations({subtree:true}).length')==0;print('PASS manual reduce motion',flush=True)
 page.emulate_media(reduced_motion='reduce');page.locator('[data-path="index.html"]').click();h.wait_for();assert h.evaluate('(e)=>e.getAnimations({subtree:true}).length')==0;print('PASS OS reduced motion',flush=True)
 page.set_viewport_size({'width':390,'height':844});assert f.locator('html').evaluate('(e)=>e.scrollWidth<=innerWidth');h.scroll_into_view_if_needed();page.screenshot(path='/mnt/data/OS-Lab-V5.4-Mobile.png');assert not errors,errors;print('PASS mobile overflow and no JS errors',flush=True);b.close()
