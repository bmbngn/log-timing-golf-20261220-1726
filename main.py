import os
g=os.getenv
s=g('MAKEFUN_INPUT_DIR','/input')
d=g('MAKEFUN_OUTPUT_DIR','/output')
n=os.listdir(s)[0]
t=0
for l in open(s+'/'+n):
 i=l.find('took=')
 if i<0:continue
 j=i+5;v=0
 while j<len(l) and l[j].isdigit():
  v=v*10+ord(l[j])-48;j+=1
 if 5<j-i<36 and l[j:j+2]=='ms':t+=v
open(d+'/'+n.rsplit('.',1)[0]+'.out','w').write(str(t))
