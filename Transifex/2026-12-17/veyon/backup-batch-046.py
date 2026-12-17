import base64, json, pathlib, subprocess
root = pathlib.Path(__file__).parent
repo = 'yeager/translations'
prefix = 'Transifex/2026-12-16/veyon/'
files = ['README.md', 'review-batch-046.json', 'review-batch-046-readback.json', 'reviewed-rows-043.json', 'reviewed-rows-all.json', 'review-progress.json', 'svlang-anglicisms-046.txt', 'svlang-writing-rules-046.txt', 'hunspell-046.txt']
for name in files:
    local = (root / name).read_bytes()
    remote_path = prefix + name
    get = subprocess.run(['gh','api',f'repos/{repo}/contents/{remote_path}'],capture_output=True,text=True)
    payload = {'message': f'Back up verified Veyon batch 046: {name}', 'content': base64.b64encode(local).decode()}
    if get.returncode == 0:
        payload['sha'] = json.loads(get.stdout)['sha']
    elif 'Not Found' not in get.stderr:
        raise SystemExit(f'GET failed for {remote_path}: {get.stderr}')
    put = subprocess.run(['gh','api',f'repos/{repo}/contents/{remote_path}','--method','PUT','--input','-'],input=json.dumps(payload),capture_output=True,text=True)
    if put.returncode:
        raise SystemExit(f'PUT failed for {remote_path}: {put.stderr}')
    result=json.loads(put.stdout)
    print(remote_path, result['commit']['sha'])
