import os,bisect
g=os.getenv
I=g('MAKEFUN_INPUT_DIR','/input');O=g('MAKEFUN_OUTPUT_DIR','/output')
n=os.listdir(I)[0]
d=map(int,open(I+'/'+n).read().split())
f=open(O+'/'+n[:-2]+'out','w')
for _ in[0]*next(d):
 a=[]
 for _ in[0]*next(d):
  x=next(d);a[(j:=bisect.bisect_left(a,x)):j+1]=[x]
 print(len(a),file=f)
