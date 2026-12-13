import os
f=os.listdir('/input')[0]
a=open('/input/'+f).read().split()[1:]
o=open('/output/'+f[:-2]+'out','w').write
while a:
 r,w=map(int,a[:2]);w+=1;g='#'*w+'#'.join(a[2:2+r])+'#'*w;a=a[2+r:];e=g.find('E');v=u={g.find('S')};d=0
 while u and{e}-u:d+=1;u={p+x for p in u for x in(1,-1,w,-w)if g[p+x]!='#'}-v;v|=u
 o(f'{u and d or-1}\n')