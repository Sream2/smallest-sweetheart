import json,os,re
W=re.compile(r'\w+').findall
L=lambda s:[w.lower()for w in W(s)]
I,O=os.getenv('MAKEFUN_INPUT_DIR','/input'),os.getenv('MAKEFUN_OUTPUT_DIR','/output')
for f in os.listdir(I):
 if f[-3:]=='.in':
  c=json.load(open(I+'/'+f,'rb'))
  M={w.lower()for w in W(c['message'])if len(w)>2}
  R=[];P=''
  for h in c['history']:
   if h[0]!='u':P=h[11:]
   elif M&{w.lower()for w in W(h[6:])if len(w)>2}:R+=[n for n in W(h[6:])if n!='I'and n[0].isupper()]
  r=' '.join([c['name'],{'hap':'yay','sad':'hug','tir':'nap','anx':'safe','ang':'rant','exc':'hype','lon':'visit','bor':'game'}[c['mood'][:3]]]+[*dict.fromkeys(R)])
  if L(r)==L(P):r+=' x'
  E=[*dict.fromkeys(w for w in W(c['message'])if w!='I'and w[0].isupper())]
  while len(E)>10:E=[' '.join(E[i:i+2])for i in range(0,len(E),2)]
  json.dump({'reply':r,'remember':E},open(O+'/'+f[:-3]+'.out','w'))
