import os,bisect
i=os.listdir('/input')[0]
d=map(int,open('/input/'+i).read().split())
f=open('/output/'+i[:-2]+'out','w')
for _ in[0]*next(d):
 a=[]
 for _ in[0]*next(d):
  x=next(d);a[(j:=bisect.bisect_left(a,x)):j+1]=[x]
 print(len(a),file=f)
