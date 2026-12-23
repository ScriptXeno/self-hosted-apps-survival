# Today's GitHub state of every app that was on the awesome-selfhosted list in April 2022 (and of today's list). Usage: gh_state.py then.json out.json
import json,re,subprocess,sys,time
P=json.load(open(sys.argv[1],encoding='utf-8'))['projects'];G=re.compile(r'https?://(?:www\.)?github\.com/([\w.-]+)/([\w.-]+?)(?:\.git)?(?:[/#?].*)?$')
R=[]
for p in P:
    m=G.match(p.get('source_code_url') or '') or G.match(p.get('website_url') or '')
    R.append({'name':p['name'],'tags':p['tags'],'website':p['website_url'],'source':p['source_code_url'],'repo':'/'.join(m.groups()) if m else None})
repos=sorted({r['repo'] for r in R if r['repo']});out={}
for i in range(0,len(repos),40):
    b=repos[i:i+40]
    q='query{'+' '.join(f'r{j}:repository(owner:"{x.split("/")[0]}",name:"{x.split("/")[1]}"){{nameWithOwner isArchived pushedAt createdAt stargazerCount defaultBranchRef{{target{{...on Commit{{committedDate}}}}}}}}' for j,x in enumerate(b))+'}'
    r=subprocess.run(['gh','api','graphql','-f','query='+q],capture_output=True,text=True,encoding='utf-8');d=json.loads(r.stdout or '{}').get('data')
    if d is None: print('FAIL',i,r.stderr[:200]);continue
    for j,x in enumerate(b):
        v=d.get(f'r{j}');out[x]=v and {'now':v['nameWithOwner'],'archived':v['isArchived'],'stars':v['stargazerCount'],'created':v['createdAt'][:10],'last':((v['defaultBranchRef'] or {}).get('target') or {}).get('committedDate','')[:10]}
    time.sleep(1)
for r in R: r['gh']=out.get(r['repo'],'n/a') if r['repo'] else 'n/a'
json.dump(R,open(sys.argv[2],'w',encoding='utf-8'),indent=0);print(len(R),'on github',sum(bool(r['repo']) for r in R),'missing',sum(r['gh'] is None for r in R))
