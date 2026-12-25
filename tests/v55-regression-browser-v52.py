from pathlib import Path
from playwright.sync_api import sync_playwright
base=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(viewport={'width':1440,'height':1000},reduced_motion='reduce');errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content((base/'OS-Lab-Offline.html').read_text());page.locator('#boot-enter').click();f=page.frame_locator('#viewer')
 def route(t):
  page.locator(f'[data-path="{t}/index.html"]').click();f.locator('#liveCode').wait_for()
 def panel():return f.locator('#liveCode').inner_text()
 route('task1');f.locator('#data').fill('2,4\n3,2\n10,1');f.locator('#algo').select_option('RR');f.locator('#run').click();assert 'CPU Idle' in panel();f.locator('#next').click();assert 'P1 執行 2' in panel();f.locator('#prev').click();assert 'CPU Idle' in panel();print('PASS CPU custom input, idle, next, previous',flush=True)
 for a in ['FCFS','SJF','SRTF','RR']:
  f.locator('#algo').select_option(a);f.locator('#run').click();f.locator('#next').click();assert a in panel();assert f.locator('.live-active').count()>0
 print('PASS four CPU algorithms',flush=True)
 route('task2');f.locator('#b0').click();assert 'T1 LOAD' in panel();f.locator('#b1').click();assert 'T2 LOAD' in panel();f.locator('#lost').click();assert '操作 6' in panel();assert '1 → 1' in panel();f.locator('#mode').select_option('mutex');f.locator('#b0').click();f.locator('#b1').click();assert '指令尚未執行' in panel();f.locator('#safe').click();assert '1 → 2' in panel();print('PASS synchronization manual, blocked and presets',flush=True)
 route('task3');f.locator('#data').fill('1 2 3 1 4 1 2 5');f.locator('#n').fill('3');
 for a in ['FIFO','LRU','Clock','OPT']:
  f.locator('#algo').select_option(a);f.locator('#run').click();f.locator('#next').evaluate('(el)=>{for(let i=0;i<4;i++)el.click()}');assert '存取 5/8' in panel();assert 'Fault' in panel();assert a in panel();f.locator('#prev').click();assert 'Hit' in panel()
 print('PASS four page algorithms, custom references, rewind',flush=True)
 f.locator('#algo').select_option('LRU');f.locator('#run').click();f.locator('#speed').select_option('250');f.locator('#play').click();page.wait_for_timeout(330);f.locator('#play').click();assert '存取 2/8' in panel();print('PASS autoplay synchronization',flush=True)
 page.set_viewport_size({'width':390,'height':844});assert f.locator('html').evaluate('(e)=>e.scrollWidth<=innerWidth');assert not errors,errors;print('PASS mobile and no page errors',flush=True);b.close()
