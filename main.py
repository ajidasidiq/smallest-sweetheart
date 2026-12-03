import json,os,re
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'beside','bored':'game'}
w=lambda s:re.findall(r'\w+',s)
n=lambda x:x!='I' and x[0].isupper()
f=os.listdir('/input')[0]
d=json.load(open('/input/'+f,encoding='utf-8'))
a,b,h,s=d['name'],d['mood'],d['history'],d['message']
m={x.lower() for x in w(s) if len(x)>2}
u=[x[6:] for x in h if x[:6]=='user: ']
c=[x[11:] for x in h if x[:11]=='companion: ']
r=[]
for l in u:
 if any(len(x)>2 and x.lower() in m for x in w(l)):
  for x in w(l):
   if n(x) and x not in r:r.append(x)
t='oh '+a+', '+M[b]+'!'
if r:t+=' i remember '+' and '.join(r)+'.'
if c and [x.lower() for x in w(t)]==[x.lower() for x in w(c[-1])]:t+=' again'
o={'reply':t,'remember':['mentioned '+x for x in dict.fromkeys(y for y in w(s) if n(y))][:10]}
open('/output/'+f[:-3]+'.out','w',encoding='utf-8').write(json.dumps(o,ensure_ascii=False)+'\n')
