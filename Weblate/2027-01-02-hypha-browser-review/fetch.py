import pathlib,requests
p=pathlib.Path(__file__).parent
s=requests.Session()
s.headers['Authorization']='Token '+(pathlib.Path.home()/'.config/weblate/hosted.token').read_text().strip()
r=s.get('https://hosted.weblate.org/api/translations/hypha/hypha-core/sv/file/',params={'format':'po'},timeout=40)
r.raise_for_status()
(p/'live.po').write_bytes(r.content)
