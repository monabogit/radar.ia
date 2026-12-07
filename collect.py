import json, urllib.request, urllib.parse, datetime, time, pathlib
ROOT=pathlib.Path(__file__).resolve().parent
QUERIES={'IA générale':'topic:artificial-intelligence stars:>50','Agents IA':'agentic-ai in:name,description stars:>10','Skills':'claude skills in:name,description,readme stars:>5','Plugins':'ai plugin in:name,description stars:>5','MCP':'mcp server in:name,description stars:>5','Automatisation':'ai automation in:name,description stars:>10'}
path=ROOT/'data.json'
try: old=json.loads(path.read_text(encoding='utf-8'))
except: old={}
data=old.get('categories',{});errors=[]
for category,query in QUERIES.items():
 url='https://api.github.com/search/repositories?'+urllib.parse.urlencode({'q':query+' archived:false fork:false','sort':'stars','order':'desc','per_page':50})
 try:
  req=urllib.request.Request(url,headers={'Accept':'application/vnd.github+json','User-Agent':'radar-ia-monitor'})
  with urllib.request.urlopen(req,timeout=35) as r: items=json.load(r)['items']
  data[category]=[{k:x.get(k) for k in ('full_name','html_url','description','stargazers_count','forks_count','language','created_at','pushed_at','topics')} for x in items]
  print(category,len(items))
 except Exception as e:errors.append(f'{category}: {e}')
 time.sleep(7)
if not data:raise RuntimeError('Aucune donnée GitHub récupérée : '+str(errors))
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
path.write_text(json.dumps({'updated':now,'categories':data,'errors':errors},ensure_ascii=False,indent=2),encoding='utf-8')
print('Terminé',now,'erreurs:',errors)
