import asyncio,json,os,pathlib,socket,subprocess,sys,tempfile,time,urllib.request
from playwright.async_api import async_playwright
root=pathlib.Path(sys.argv[1])
def port():
    with socket.socket() as s:
        s.bind(('127.0.0.1',0));return s.getsockname()[1]
def post(url,data):
    req=urllib.request.Request(url,data=json.dumps(data).encode(),headers={'Content-Type':'application/json'})
    return json.load(urllib.request.urlopen(req,timeout=10))
async def main():
    ma,app=port(),port()
    with tempfile.TemporaryDirectory() as tmp:
        settings=pathlib.Path(tmp)/'settings.json'
        settings.write_text(json.dumps({'ma':{'server':f'http://127.0.0.1:{ma}','token':'testtoken'},'player':'player1'}))
        mock=subprocess.Popen([sys.executable,str(root/'tests/mock_ma.py'),str(ma)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        server=subprocess.Popen([sys.executable,str(root/'serve.py'),str(app),'--settings',str(settings)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        try:
            base=f'http://127.0.0.1:{app}/'
            for _ in range(100):
                try:
                    code=post(base+'api/pair',{})['code'];break
                except OSError:await asyncio.sleep(.1)
            else:raise RuntimeError('server did not start')
            state=json.load(urllib.request.urlopen(base+f'api/setup?k={code}'))
            assert state['languages']['sv'].startswith('Svenska'),state['languages']
            post(base+f'api/setup?k={code}',{'lang':'sv'})
            async with async_playwright() as p:
                browser=await p.chromium.launch()
                page=await browser.new_page(viewport={'width':2560,'height':720})
                errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
                await page.goto(base+'?browse=60')
                await page.wait_for_selector('.shelf.active .book',timeout=20000)
                await page.wait_for_function("document.documentElement.lang === 'sv'",timeout=20000)
                label=(await page.locator('#modes button').first.inner_text()).strip()
                assert label.upper()=='ALBUM',label
                assert not errors,errors
                print('Swedish locale selected, album label rendered, no page errors:',label)
                await browser.close()
        finally:
            server.terminate();mock.terminate()
            server.wait(timeout=10);mock.wait(timeout=10)
asyncio.run(main())
