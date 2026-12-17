from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as pl:
 browser=pl.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);ctx=browser.new_context(viewport={'width':393,'height':852},device_scale_factor=2,is_mobile=True,has_touch=True,accept_downloads=True);page=ctx.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_default_timeout(3500);page.set_content((p/'index.html').read_text());page.get_by_text('0.77%',exact=True).first.wait_for()
 def tiles():return page.locator('.subtile').evaluate_all('(els)=>els.map(e=>e.dataset.sub)')
 def sub(key):page.locator('.subtile').filter(has=page.locator('span.subtext')).locator('visible=true') if False else None;page.locator('[data-sub='+__import__('json').dumps(key)+']').click();page.locator('.sub-view-title').wait_for();assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),key
 def back():page.locator('#ios-back').click()
 def inspect_all():
  labels=tiles();print(labels)
  for key in labels:sub(key);back()
  return labels
 print('Overview');assert 'Inflation trend' in inspect_all();page.screenshot(path=str(p/'preview.png'),full_page=True)
 page.locator('[data-model=B]').first.click();print('B');assert 'Subclass explorer' in inspect_all();sub('Subclass explorer');page.locator('#filter').select_option('selected');assert '75 matching subclasses' in page.locator('#subrows').inner_text();page.locator('#search').fill('072');assert 'matching subclasses' in page.locator('#subrows').inner_text();back();page.screenshot(path=str(p/'preview_model.png'),full_page=True)
 for id in ['A','C']:
  page.locator('#nav [data-go=models]').click();page.locator('[data-model='+id+']').first.click();print(id);assert 'Monthly assessment' in inspect_all()
 page.locator('#nav [data-go=rankings]').click();print('Rankings');assert 'rank:B' in inspect_all();sub('rank:main');assert '0.603' in page.locator('#main').inner_text();back();sub('rank:A');assert '0.569' in page.locator('#main').inner_text();page.locator('#cohort').select_option('release60');assert '0.461' in page.locator('#main').inner_text();page.locator('[data-metric=mae]').click();assert page.locator('.sub-view-title').inner_text()=='Model A';back();
 page.locator('[data-go=monitor]').click();print('Monitor');assert 'Scenario lab' in inspect_all();sub('Scenario lab');page.locator('#weight').fill('3');page.locator('#shock').fill('20');assert '+0.600 pp' in page.locator('#scenario').inner_text();back();page.screenshot(path=str(p/'preview_monitor.png'),full_page=True)
 page.locator('[data-go=archive]').click();print('Archive');assert 'Frozen forecasts' in inspect_all();sub('Snapshot management');with_download=page.expect_download()
 with with_download as dl:page.locator('#export').click()
 assert dl.value.suggested_filename.endswith('.json');page.on('dialog',lambda d:d.accept());page.locator('#file').set_input_files('/mnt/data/inflation_app/snapshot.json');page.wait_for_timeout(200);assert not errors,errors
 page.locator('[data-go=overview]').click();assert '0.77%' in page.locator('#main').inner_text();print('PASS all subnavigation, filtering, ranking, scenario, export/import, no JS errors.');browser.close()
