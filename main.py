import bisect,glob
file,=glob.glob('/input/*');w=open('/out'+file[3:-2]+'out','w')
for s in[*open(file)][2::2]:
 b=[]
 for x in map(int,s.split()):j=bisect.bisect(b,x-1);b[j:j+1]=x,
 print(len(b),file=w)