# For every 2022 app whose repository is archived, gone or without a commit for a year: is it dead, or did it move? Reads description, homepage and the README's lines that say so.
import json,re,subprocess,time
A=json.load(open('then_state.json',encoding='utf-8'));N={r['name'].lower():r for r in json.load(open('now_state.json',encoding='utf-8'))}
def st(g): return 'n/a' if g=='n/a' else 'gone' if g is None else 'archived' if g['archived'] else 'active' if g['last']>='2025-12-23' else 'quiet'
X=[r for r in A if st(r['gh']) in('archived','quiet')];K=re.compile(r'moved|migrat|successor|new repo|new home|continu|no longer|unmaintained|not maintained|deprecat|discontinu|archived|abandon|superseded|replaced by|maintenance mode|end of life|looking for (a )?(new )?maintainer|use .{0,40} instead|rewrite|rewritten|v2\b',re.I)
for i in range(0,len(X),20):
    b=X[i:i+20]
    f=' '.join(f'{a}:object(expression:"HEAD:{n}"){{...on Blob{{text}}}}' for a,n in(('a','README.md'),('b','readme.md'),('c','README.rst'),('d','Readme.md'),('e','README')))
    q='query{'+' '.join(f'r{j}:repository(owner:"{r["gh"]["now"].split("/")[0]}",name:"{r["gh"]["now"].split("/")[1]}"){{description homepageUrl archivedAt {f}}}' for j,r in enumerate(b))+'}'
    d=json.loads(subprocess.run(['gh','api','graphql','-f','query='+q],capture_output=True,text=True,encoding='utf-8').stdout or '{}').get('data') or {}
    for j,r in enumerate(b):
        v=d.get(f'r{j}') or {};t=next((v[a]['text'] for a in 'abcde' if v.get(a) and v[a].get('text')),'')
        r['desc']=v.get('description');r['home']=v.get('homepageUrl');r['archivedAt']=(v.get('archivedAt') or '')[:10];r['notes']=[l.strip()[:220] for l in t.splitlines()[:60] if K.search(l)][:4]
    time.sleep(1)
for r in X:
    n=N.get(r['name'].lower());r['nowlist']=n and {'repo':n['repo'],'source':n['source'],'state':st(n['gh'])}
json.dump(X,open('stopped.json','w',encoding='utf-8'),indent=0,ensure_ascii=False)
print(len(X),'with a note',sum(bool(r['notes']) for r in X),'still on the list',sum(bool(r['nowlist']) for r in X))
