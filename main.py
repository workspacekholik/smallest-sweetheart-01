import json,os,re
M={'hap':'yay','sad':'hug','tir':'nap','anx':'calm','ang':'vent','exc':'hype','lon':'alone','bor':'game'}
W=re.compile(r'\w+').findall
I=os.getenv('MAKEFUN_INPUT_DIR','/input')
O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0]
n,m,h,s=json.load(open(I+'/'+f)).values()
U=[x[6:] for x in h if x[0]=='u']
P=[x[11:] for x in h if x[0]=='c']
g={w.lower() for w in W(s) if w[2:]}
R=[w for l in U if any(x[2:] and x.lower() in g for x in W(l)) for w in W(l) if w!='I' and w[0].isupper()]
r=' '.join([n,M[m[:3]]]+R)
if P and [w.lower() for w in W(r)]==[w.lower() for w in W(P[-1])]:r+=' more'
q=[w for w in W(s) if w!='I' and w[0].isupper()]
open(O+'/'+f[:-2]+'out','w').write(json.dumps({'reply':r,'remember':[' '.join(q)]*(q!=[])}))
