import json,os,re
W=re.compile(r'[^\W_]+').findall
def N(s):return[w for w in W(s) if w[0].isupper() and w!='I']
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'together','bored':'game'}
for f in os.listdir('/input'):
 if f.endswith('.in'):
  d=json.load(open('/input/'+f,'rb'))
  h=d['history'];m=d['message']
  w={x.lower() for x in W(m) if len(x)>2}
  u=[x[6:] for x in h if x[:6]=='user: ']
  b=[x for x in u if any(len(y)>2 and y.lower() in w for y in W(x))]
  r=list(dict.fromkeys(n for x in b for n in N(x)))
  c=[x[11:] for x in h if x[:11]=='companion: ']
  p='Oh '+d['name']+', '+M[d['mood']]+'! I still remember '+(' and '.join(r) if r else 'you')+'.'
  if c and W(p.lower())==W(c[-1].lower()):p+=' again'
  os.makedirs('/output',exist_ok=True)
  open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':p,'remember':['met '+n for n in N(m)]})+'\n')
