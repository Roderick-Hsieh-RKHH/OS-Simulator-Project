from playwright.sync_api import sync_playwright
from pathlib import Path
base=Path(__file__).resolve().parents[1];errors=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(viewport={'width':1280,'height':900});page.on('pageerror',lambda e:errors.append(str(e)))
 def check(name,fn):
  fn();print('PASS '+name)
 def home(): page.goto('http://127.0.0.1:8765/index.html');assert page.locator('.lab-grid a').count()==3;page.screenshot(path=str(base/'tests'/'preview.png'));page.locator('.theme-toggle').click();assert page.locator('html').get_attribute('class')=='dark';page.locator('.theme-toggle').click()
 check('Homepage links and theme',home)
 def cpu():
  page.locator('.lab-grid a').nth(0).click();page.select_option('#algo','SRTF');page.click('#run');assert page.locator('#rows tr').count()==4;assert page.locator('#stats .metric').count()==4;page.click('#next');assert '區段 2' in page.locator('#queue').inner_text();page.click('#random');assert page.locator('#rows tr').count()==6;page.locator('header a').click()
 check('CPU SRTF, stats, next, random, return',cpu)
 def sync():
  page.locator('.lab-grid a').nth(1).click();page.click('#lost');assert 'counter = 1' in page.locator('#message').inner_text();page.click('#safe');assert 'counter = 2' in page.locator('#message').inner_text();page.click('#auto');page.wait_for_function("document.querySelector('#message').textContent.includes('counter = 2')",timeout=10000);page.locator('header a').click()
 check('Synchronization demos and animated playback',sync)
 def mem():
  page.locator('.lab-grid a').nth(2).click();page.click('#belady');assert page.locator('#sensitivity tr').nth(3).locator('td').nth(1).inner_text()=='9';assert page.locator('#sensitivity tr').nth(4).locator('td').nth(1).inner_text()=='10';page.select_option('#algo','OPT');page.click('#run');assert page.locator('#bars .barrow').count()==4;page.click('#next');assert '步驟 2' in page.locator('#current').inner_text();page.locator('header a').click()
 check('Memory Belady, OPT, charts, next, return',mem)
 page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');print('PASS mobile homepage width');assert not errors,errors;print('PASS no uncaught JavaScript errors');b.close()
