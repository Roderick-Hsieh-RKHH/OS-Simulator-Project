from pathlib import Path
from playwright.sync_api import sync_playwright
base=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(viewport={'width':1440,'height':1000},reduced_motion='reduce');errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content((base/'OS-Lab-Offline.html').read_text());page.locator('#boot-enter').click();f=page.frame_locator('#viewer');f.locator('.lab-grid').wait_for();assert f.locator('.os-topbar').count()==0;assert page.locator('.os-topbar').count()==1
 print('PASS single navigation and desktop preview',flush=True)
 for target,selector in [('task1','#run'),('task2','#lost'),('task3','#belady'),('learn','#ch10'),('extra','#bp'),('advanced','#prun'),('research','#arun'),('quiz','#chapter'),('code','#example')]:
  page.locator(f'[data-path="{target}/index.html"]').click();f.locator(selector).wait_for();assert page.locator(f'[data-path="{target}/index.html"]').get_attribute('aria-current')=='true';print('PASS route '+target,flush=True)
 for name,last in [('rr','9'),('race','"counter": 1'),('mutex','"counter": 2'),('lru','"fault": 6'),('mlfq','P1'),('tlb','2'),('ws','"size": 3'),('dead','deadlocked')]:
  f.locator('#example').select_option(name);f.locator('#next').evaluate('(el)=>{let n=0;while(!el.disabled&&n++<500)el.click();if(!el.disabled)throw Error("step limit")}');assert last in f.locator('#snapshot').inner_text();assert f.locator('.trace-active').count()==1;f.locator('#prev').click();assert f.locator('#next').is_enabled();print('PASS trace '+name,flush=True)
 f.locator('#speed').select_option('250');f.locator('#reset').click();f.locator('#play').click();page.wait_for_timeout(350);assert f.locator('#position').input_value()!='0';f.locator('#play').click();print('PASS autoplay',flush=True)
 page.locator('[data-path="quiz/index.html"]').click();f.locator('#chapter').select_option('1');f.locator('#questions button').first.click();assert '已答 1' in f.locator('#score').inner_text();print('PASS quiz',flush=True)
 page.locator('[data-path="research/index.html"]').click();f.locator('#arun').click();assert '2.500' in f.locator('#aresult').inner_text();print('PASS research Amdahl',flush=True)
 page.set_viewport_size({'width':390,'height':844});page.locator('[data-path="index.html"]').click();f.locator('.lab-grid').wait_for();assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');assert f.locator('html').evaluate('(e)=>e.scrollWidth<=innerWidth');page.locator('[data-path="code/index.html"]').click();f.locator('#example').wait_for();assert not errors,errors;print('PASS mobile navigation and overflow',flush=True);b.close()
