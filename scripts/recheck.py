import json,re,subprocess,time,sys
sys.stdout.reconfigure(encoding='utf-8')
from rates import rows
X=[r for r in rows if r['state'] in('archived','no commit for a year')]
K=re.compile(r'rebrand|renam|now (called|known|at|lives|hosted|maintained)|ongoing|(developed|maintained|development|maintenance|continue[sd]?) .{0,30}(at|in|by|on|here)\b.{0,60}(http|github|gitlab|codeberg)|forked? (at|by|to|here)|codeberg|new version|successor|moved to|check out .{0,40}(http|github)|recommend',re.I)
for i in range(0,len(X),20):
    b=X[i:i+20];f=' '.join(f'{a}:object(expression:"HEAD:{n}"){{...on Blob{{text}}}}' for a,n in(('a','README.md'),('b','readme.md'),('c','README.rst'),('d','Readme.md'),('e','README')))
    q='query{'+' '.join(f'r{j}:repository(owner:"{r["repo"].split("/")[0]}",name:"{r["repo"].split("/")[1]}"){{pushedAt refs(refPrefix:"refs/heads/",first:100){{nodes{{name target{{...on Commit{{committedDate}}}}}}}} {f}}}' for j,r in enumerate(b))+'}'
    d=json.loads(subprocess.run(['gh','api','graphql','-f','query='+q],capture_output=True,text=True,encoding='utf-8').stdout or '{}').get('data') or {}
    for j,r in enumerate(b):
        v=d.get(f'r{j}') or {};t=next((v[a]['text'] for a in 'abcde' if v.get(a) and v[a].get('text')),'')
        br=[(n['name'],n['target'].get('committedDate','')[:10]) for n in (v.get('refs') or {}).get('nodes',[]) if n['target'].get('committedDate','')>='2025-12-23']
        h=[l.strip()[:170] for l in t.splitlines()[:40] if K.search(l)][:2]
        if br and r['state']!='archived': print('BRANCH',r['name'],r['repo'],r['last_commit'],br[:3])
        if h: print('NOTE',r['name'],r['repo'],r['last_commit'],'|',' // '.join(h))
    time.sleep(1)
