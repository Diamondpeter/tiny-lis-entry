import os,bisect as b
e=next
i='/input/'
n=os.listdir(i)[0]
d=map(int,open(i+n).read().split())
f=open(f'/output/{n[:-2]}out','w')
for _ in[0]*e(d):
 a=[]
 for _ in[0]*e(d):x=e(d);j=b.bisect(a,x-1);a[j:j+1]=[x]
 print(len(a),file=f)
