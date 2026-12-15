import bisect,glob
file,=glob.glob('/input/*');w=open('/out'+file[3:-2]+'out','w')
for s in[*open(file)][2::2]:
 a=[]
 for x in map(int,s.split()):j=bisect.bisect(a,x-1);a[j:j+1]=x,
 print(len(a),file=w)