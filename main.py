import bisect as b,os
e=next
n=os.listdir(i:='/input/')[0]
d=map(int,open(i+n).read().split())
f=open('/output/%sout'%n[:-2],'w')
exec("a=[]\nfor _ in[0]*e(d):x=e(d);j=b.bisect(a,x-1);a[j:j+1]=x,\nprint(len(a),file=f);"*e(d))
