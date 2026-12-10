"""Verify all TWoTS+ Swedish targets and canonical TMX against the live Transifex API."""
import json
from pathlib import Path
import requests
import xml.etree.ElementTree as ET

D = Path(__file__).parent
RID = 'o:openxcom:p:openxcom-mods:r:twots-the-world-of-terrifying-silence'
BASE = 'https://rest.api.transifex.com'
config = {}
for line in (Path.home() / '.config/l10n/transifex.env').read_text().splitlines():
    if '=' in line and not line.lstrip().startswith('#'):
        key, value = line.split('=', 1)
        config[key] = value.strip().strip('"\'')
session = requests.Session()
session.headers.update({'Authorization': 'Bearer ' + config['TRANSIFEX_TOKEN'], 'Accept': 'application/vnd.api+json'})

def get_all(path, params):
    url = BASE + '/' + path
    results = []
    while url:
        response = session.get(url, params=params, timeout=30)
        response.raise_for_status()
        payload = response.json()
        results.extend(payload['data'])
        url = payload.get('links', {}).get('next')
        params = None
    return results

strings = get_all('resource_strings', {'filter[resource]': RID})
translations = get_all('resource_translations', {'filter[resource]': RID, 'filter[language]': 'l:sv'})
assert len(strings) == len(translations) == 1187
api = {t['relationships']['resource_string']['data']['id']: (t['attributes'].get('strings') or {}).get('other', '') for t in translations}
assert not [key for key, value in api.items() if not value]
tmx_root = ET.parse(D / 'sv-transifex-openxcom-mods-twots-plus.tmx').getroot()
tmx = {tu.get('tuid'): {seg.attrib.get('{http://www.w3.org/XML/1998/namespace}lang'): seg.find('seg').text or '' for seg in tu.findall('tuv')} for tu in tmx_root.findall('.//tu')}
assert len(tmx) == 1187
assert all(api.get(key) == value.get('sv') for key, value in tmx.items())
print('Verified: 1,187/1,187 translated; 0 blank; 0 API/TMX mismatches')
