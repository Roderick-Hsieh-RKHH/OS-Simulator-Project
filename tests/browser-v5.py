from pathlib import Path
from playwright.sync_api import sync_playwright
base=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content((base/'OS-Lab-Offline.html').read_text());f=page.frame_locator('#viewer')
 page.locator('[data-path="code/index.html"]').click();f.locator('#example').wait_for();
 for name,last in [('rr','9'),('race','"counter": 1'),('mutex','"counter": 2'),('lru','"fault": 6'),('mlfq','P1'),('tlb','2'),('ws','"size": 3'),('dead','deadlocked')]:
  f.locator('#example').select_option(name)
  while f.locator('#next').is_enabled():f.locator('#next').click()
  assert last in f.locator('#snapshot').inner_text(),name
  assert f.locator('.trace-active').count()==1
  f.locator('#prev').click();assert f.locator('#next').is_enabled();print('PASS trace '+name,flush=True)
 f.locator('#speed').select_option('250');f.locator('#reset').click();f.locator('#play').click();page.wait_for_timeout(350);assert f.locator('#position').input_value()!='0';f.locator('#play').click();print('PASS autoplay',flush=True)
 page.locator('[data-path="quiz/index.html"]').click();f.locator('#chapter').select_option('1');f.locator('#questions button').first.click();assert '已答 1' in f.locator('#score').inner_text();print('PASS quiz',flush=True)
 page.locator('[data-path="research/index.html"]').click();f.locator('#arun').click();assert '2.500' in f.locator('#aresult').inner_text();print('PASS research Amdahl',flush=True)
 assert not errors,errors;b.close()
