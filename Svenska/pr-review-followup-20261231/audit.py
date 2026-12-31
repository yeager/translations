#!/usr/bin/env python3
"""Read-only review-thread audit of open PRs authored by the authenticated user."""
import json
import subprocess
from pathlib import Path
root=Path(__file__).resolve().parent
def run(*args):
    return subprocess.check_output(args,text=True)
prs=json.loads(run('gh','search','prs','--author','@me','--state','open','--limit','1000','--json','repository,number,title,url'))
out=[]
for i in range(0,len(prs),8):
    chunk=prs[i:i+8]
    fields=[]
    for j,p in enumerate(chunk):
        owner,repo=p['repository']['nameWithOwner'].split('/')
        fields.append(f'p{j}:repository(owner:{json.dumps(owner)},name:{json.dumps(repo)}){{pullRequest(number:{p["number"]}){{state reviewDecision reviewThreads(first:100){{pageInfo{{hasNextPage}} nodes{{isResolved isOutdated comments(first:20){{pageInfo{{hasNextPage}} nodes{{author{{login}} body path line}}}}}}}}}}}}')
    response=json.loads(run('gh','api','graphql','-f','query=query{'+''.join(fields)+'}'))
    if response.get('errors'):
        raise RuntimeError(response['errors'])
    for j,p in enumerate(chunk):
        pr=response['data'][f'p{j}']['pullRequest']
        if pr is None:
            out.append({**p,'unavailable':True})
            continue
        threads=pr['reviewThreads']
        active=[t for t in threads['nodes'] if not t['isResolved'] and not t['isOutdated']]
        out.append({**p,'reviewDecision':pr['reviewDecision'],'activeThreadCount':len(active),'activeThreadPaths':[c['path'] for t in active for c in t['comments']['nodes']],
                    'threadsTruncated':threads['pageInfo']['hasNextPage'],
                    'commentsTruncated':any(t['comments']['pageInfo']['hasNextPage'] for t in active)})
(root/'results.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(f"{len(out)} PRs, {sum(bool(p.get('activeThreadCount')) for p in out)} with active threads")
