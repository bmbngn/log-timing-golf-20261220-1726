import os,re
n=os.listdir('/input')[0]
open('/output/'+n[:-2]+'out','w').write(str(sum(map(int,re.findall(r'took=(\d+)ms',open('/input/'+n).read())))))