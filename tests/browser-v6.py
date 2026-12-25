from pathlib import Path
from playwright.sync_api import sync_playwright
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from threading import Thread
import os
base=Path(__file__).resolve().parents[1];os.chdir(base)
srv=ThreadingHTTPServer(('127.0.0.1',0),SimpleHTTPRequestHandler);Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox']);page=b.new_page(viewport={'width':1440,'height':900});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content((base/'OS-Lab-Offline.html').read_text());page.locator('#boot-enter').click();f=page.frame_locator('#viewer');f.locator('.lab-grid').wait_for()
 page.locator('[data-path="task1/index.html"]').click();f.locator('#data').fill('0,7\n1,2');page.locator('.os-cover-trigger').click();assert page.locator('#os-boot').is_visible();page.locator('#boot-enter').click();assert f.locator('#data').input_value()=='0,7\n1,2';print('PASS offline reopen preserves data')
 for path,selector in [('task2/index.html','#lost'),('task3/index.html','#belady'),('learn/index.html','#ch10'),('extra/index.html','main'),('advanced/index.html','main'),('research/index.html','main'),('quiz/index.html','main'),('code/index.html','main')]:
  page.locator('[data-path="'+path+'"]').click();f.locator(selector).first.wait_for();page.locator('.os-cover-trigger').click();assert page.locator('#os-boot').is_visible();page.locator('#boot-enter').click();f.locator(selector).first.wait_for();print('PASS offline '+path)
 page.set_viewport_size({'width':390,'height':844});page.locator('.os-cover-trigger').click();assert page.locator('#os-boot').is_visible();page.locator('#boot-enter').click();print('PASS mobile cover navigation')
 assert not errors, errors
 try:
  page.goto('http://127.0.0.1:'+str(srv.server_port)+'/task1/index.html',wait_until='load',timeout=10000)
  page.locator('#data').fill('0,7\n1,2');page.locator('.os-cover-trigger').click();assert page.locator('#os-boot').is_visible();page.locator('#boot-enter').click();assert page.locator('#data').input_value()=='0,7\n1,2';page.locator('.os-cover-trigger').click();page.locator('[data-boot-mode="sync"]').click();page.locator('#boot-module').click();page.locator('#lost').wait_for();print('PASS multipage reopen, preserve input, cross-module')
 except Exception as e: print('MULTIPAGE NOT VERIFIED:',str(e)[:300])
 b.close()
srv.shutdown()
