from playwright.sync_api import sync_playwright
from pathlib import Path
bdir=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto((bdir/'index.html').as_uri());assert page.locator('.lab-grid a').count()==3;print('PASS local homepage')
 page.locator('.lab-grid a').nth(0).click();page.select_option('#algo','RR');page.click('#run');page.click('#next');assert '區段 2' in page.locator('#queue').inner_text();print('PASS CPU')
 page.goto((bdir/'task2/index.html').as_uri());page.click('#lost');assert 'counter = 1' in page.locator('#message').inner_text();page.click('#safe');assert 'counter = 2' in page.locator('#message').inner_text();print('PASS sync')
 page.goto((bdir/'task3/index.html').as_uri());page.click('#belady');assert page.locator('#sensitivity tr').nth(4).locator('td').nth(1).inner_text()=='10';print('PASS memory')
 page.goto((bdir/'learn/index.html').as_uri());assert page.locator('section[id]').count()==10;print('PASS chapters')
 page.goto((bdir/'extra/index.html').as_uri());page.click('#bp');assert 'full=1' in page.locator('#bm').inner_text();page.click('#unsafe');assert '不安全' in page.locator('#bankmsg').inner_text();assert '5572' in page.locator('#tm').inner_text();print('PASS extra');assert not errors,errors;b.close()
