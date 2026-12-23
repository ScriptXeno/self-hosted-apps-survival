# Final states and rates. maintained = a commit since 23 Dec 2025, or moved to another address; stopped = archived, deleted, or no commit for a year.
import json,csv,collections as C
A=json.load(open('then_state.json',encoding='utf-8'));P={p['name']:p for p in json.load(open('then.json',encoding='utf-8'))['projects']}
N=json.load(open('now_state.json',encoding='utf-8'));S={r['name']:r for r in json.load(open('stopped.json',encoding='utf-8'))}
nn={r['name'].lower():r for r in N};rp={r['repo'].lower() for r in N if r['repo']}|{r['gh']['now'].lower() for r in N if isinstance(r['gh'],dict)}
MOVED={'Firefox Sync Server','liteshort','ProcessWire','Screaming Liquid Tiger','SipXcom','unmark','Horahora','Chevereto Free','Libreddit','BicBucStriim','librengine'}  # their own page names the new project
BRANCH={'FeedHQ','Feedpushr','myDrive','PurritoBin','Trudesk','socks5-proxy-server'}  # a person has committed to another branch within the year
def state(r):
    g=r['gh']
    if g=='n/a': return 'not on GitHub'
    if g is None: return 'deleted or private'
    s=S.get(r['name'])
    if s and ((s['nowlist'] and s['nowlist']['state'] in('active','n/a')) or r['name'] in MOVED): return 'moved'
    if g['archived']: return 'archived'
    if r['name'] in BRANCH: return 'active'
    return 'active' if g['last']>='2025-12-23' else 'no commit for a year'
rows=[]
for r in A:
    g=r['gh'] if isinstance(r['gh'],dict) else {}
    on=r['name'].lower() in nn or g.get('now','').lower() in rp
    rows.append(dict(name=r['name'],state=state(r),still_listed=int(on),repo=g.get('now') or r['repo'] or '',last_commit=g.get('last',''),stars=g.get('stars',''),category=(r['tags'] or [''])[0],platforms=';'.join(P[r['name']]['platforms'] or [])))
if __name__=='__main__':
    w=csv.DictWriter(open('apps-2022.csv','w',newline='',encoding='utf-8'),rows[0]);w.writeheader();w.writerows(rows)
    G=[r for r in rows if r['state']!='not on GitHub'];OK={'active','moved'};c=C.Counter(r['state'] for r in G)
    print(len(rows),'listed still',sum(r['still_listed'] for r in rows),'github',len(G),c);st=[r for r in G if r['state'] not in OK];print('stopped %d %.1f%%'%(len(st),100*len(st)/len(G)))
    old=[r for r in st if r['last_commit'] and r['last_commit']<'2021-04-01'];print('already quiet for a year in Apr 2022',len(old));L=len(G)-len(old);print('alive then',L,'stopped since',len(st)-len(old),'%.1f%%'%(100*(len(st)-len(old))/L))
    print('last commit year',sorted(C.Counter(r['last_commit'][:4] for r in st).items()))
    print('removed from list',C.Counter(r['state'] for r in rows if not r['still_listed']))
    alive=[r for r in G if r not in old]
    for k in('category','platforms'):
        n=C.Counter();d=C.Counter()
        for r in alive:
            for v in set(r[k].split(';')): n[v]+=1;d[v]+=r['state'] not in OK
        print(k);[print('   %-45s %3d %3d %.0f%%'%(v,n[v],d[v],100*d[v]/n[v])) for v in sorted(n,key=lambda v:-d[v]/n[v]) if n[v]>=20]
