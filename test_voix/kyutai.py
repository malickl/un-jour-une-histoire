import json,subprocess,numpy as np,sphn
from huggingface_hub import HfApi,hf_hub_download
R="kyutai/tts-voices";F=HfApi().list_repo_files(R)
c=[f for f in F if f.startswith('cml-tts/fr/') and f.endswith('_enhanced.wav')]
x=[f for f in F if 'fabieng' in f and f.endswith('.wav')]
print(len(c),x)
def f0(p):
  y,sr=sphn.read(p);y=y[0];y=y[::max(1,sr//12000)];s=sr//max(1,sr//12000);P=[]
  for i in range(0,len(y)-1024,512):
    q=y[i:i+1024]
    if q.std()>.02:
      a=np.correlate(q,q,'full')[1023:];lo,hi=s//350,s//70;j=lo+a[lo:hi].argmax()
      if a[j]>.55*a[0]:P.append(s/j)
  return (np.median(P),np.std(P)) if P else (999,0)
r=[]
for f in c:
  try:r.append((*f0(hf_hub_download(R,f)),f))
  except Exception as e:print(f,e)
m=sorted([q for q in r if 85<q[0]<135],key=lambda q:-q[1]);print(m)
pick=[q[2] for q in m[:3]];pick=(x[-1:]+pick)[:4]
T=open('scripts/test-remy-original.txt',encoding='utf-8').read().strip().replace('« ','').replace(' »','')
open('k.jsonl','w').writelines(json.dumps(dict(turns=[T],voices=[f],id=f'kyutai_{i+1}'))+'\n' for i,f in enumerate(pick))
json.dump(pick,open('test_voix/kyutai_voix.json','w'))
subprocess.run('python -m moshi.run_tts --device cpu --batch-size 4 --only-wav --padding-bonus 0.5 --out-folder test_voix k.jsonl',shell=True,check=True)
