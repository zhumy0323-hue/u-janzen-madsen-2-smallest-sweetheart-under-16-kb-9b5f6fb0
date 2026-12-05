import json,os,re
f=os.listdir('/input')[0]
c=json.load(open('/input/'+f,'rb'))
m=c['message']
w=lambda s:re.findall(r'\w+',s)
N=lambda s:[n for n in w(s) if n[0].isupper()and n!='I']
mw={x.lower() for x in w(m) if len(x)>2}
U=[x[6:] for x in c['history'] if x[0]=='u']
ns=[n for x in U if any(y.lower() in mw for y in w(x)) for n in N(x)]
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
r=c['name']+', '+M[c['mood']]
if ns:r+=', I remember '+' and '.join(ns)
r+=', always here for you.'
mn=N(m)
open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':r,'remember':['mentioned '+' and '.join(mn)] if mn else []})+'\n')
