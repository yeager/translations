import asyncio,json,pathlib,socket,subprocess,sys,tempfile,time,urllib.request
from playwright.async_api import async_playwright
root=pathlib.Path(sys.argv[1]).resolve()
def port():
 with socket.socket() as s:s.bind(('127.0.0.1',0));return s.getsockname()[1]
async def main():
 ma,app=port(),port()
 with tempfile.TemporaryDirectory() as tmp:
  p=pathlib.Path(tmp)
  (p/'settings.json').write_text(json.dumps({'lang':'sv','ma':{'server':f'http://127.0.0.1:{ma}','token':'testtoken'},'player':'player1'}))
  (p/'update.json').write_text(json.dumps({'status':'ok','from_version':'1.1.1','to_version':'1.2.0','at':time.time()}))
  mock=subprocess.Popen([sys.executable,str(root/'tests/mock_ma.py'),str(ma)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
  server=subprocess.Popen([sys.executable,str(root/'serve.py'),str(app),'--settings',str(p/'settings.json')],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
  try:
   base=f'http://127.0.0.1:{app}/'
   for _ in range(100):
    try:urllib.request.urlopen(base,timeout=1).close();break
    except OSError:await asyncio.sleep(.1)
   else:raise RuntimeError('server did not start')
   async with async_playwright() as pw:
    browser=await pw.chromium.launch()
    page=await browser.new_page(viewport={'width':2560,'height':720})
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    await page.goto(base+'?browse=60')
    await page.wait_for_selector('#whatsnew.on',timeout=30000)
    assert await page.evaluate('document.documentElement.lang')=='sv'
    text=await page.locator('#whatsnew').inner_text()
    for phrase in ['Nytt i MASS 1.2.0','Sidan Källor','Klocka och väder','Sex språk','Hjälpflik','Idéer och hjälp','Okej']:
     assert phrase in text,(phrase,text)
    await page.locator('#whatsnew .wn-ok').click()
    await page.wait_for_selector('#whatsnew',state='detached')
    assert not errors,errors
    print('PASS Swedish What’s new dialog, all seven strings, dismissal, no page errors')
    await browser.close()
  finally:
   server.terminate();mock.terminate();server.wait(timeout=10);mock.wait(timeout=10)
asyncio.run(main())
