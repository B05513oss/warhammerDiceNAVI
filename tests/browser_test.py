import subprocess, time, pathlib
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).resolve().parents[1]
server=subprocess.Popen(['python','-m','http.server','8766','--directory',str(root)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
 with sync_playwright() as p:
  browser=p.chromium.launch(args=['--no-sandbox'])
  ctx=browser.new_context(viewport={'width':375,'height':667},is_mobile=True,has_touch=True,device_scale_factor=2)
  page=ctx.new_page(); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.goto('http://127.0.0.1:8766/');page.wait_for_function("navigator.serviceWorker.controller !== null")
  page.locator('#count').fill('21');page.locator('#count').press('Tab')
  page.locator('#roll').click()
  page.wait_for_function("document.querySelectorAll('#tray .focus').length===3")
  page.wait_for_function("document.querySelector('#status').textContent==='結果確定！'")
  assert page.locator('#tray .slot').count()==21
  assert int(page.locator('#good').inner_text())+int(page.locator('#bad').inner_text())==21
  page.screenshot(path='/tmp/dice-mobile.png',full_page=True)
  page.locator('[data-tab=settings]').click();page.locator('#speed').select_option('instant');page.locator('[data-tab=dice]').click()
  page.locator('#manual').click();page.locator('#manualValues').fill('1, 2, 3, 4, 5, 6');page.locator('#manualApply').click()
  assert page.locator('#good').inner_text()=='3'
  page.locator('#remove').click();assert page.locator('#tray .removed').count()==3
  page.locator('#undo').click();assert page.locator('#tray .removed').count()==0
  page.locator('#tray .slot').first.click();page.locator('#rerollSelected').click()
  page.locator('#manual').click();page.locator('#manualValues').fill('1, 2, 3, 4, 5, 6');page.locator('#manualApply').click()
  page.locator('#rerollFail').click();assert page.locator('#tray .slot').count()==6
  page.locator('#manual').click();page.locator('#manualValues').fill('1, 2, 3, 4, 5, 6');page.locator('#manualApply').click()
  page.locator('#next').click();assert page.locator('#tray .slot').count()==3
  page.locator('[data-tab=history]').click();assert page.locator('.history-item').count()>=5
  ctx.set_offline(True);page.reload();assert page.locator('#tray .slot').count()==3
  page.locator('#roll').click();assert page.locator('#tray .slot').count()==3
  page.locator('[data-tab=history]').click();assert page.locator('.history-item').count()>=6
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not errors,errors
  print('PASS: mobile viewport, 21-dice animation, manual input, remove, undo, selected/failed reroll, next, persistence, offline reload/roll, no JS errors')
  browser.close()
finally:server.terminate()
