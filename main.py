import os,re
s,d=[os.getenv(f'MAKEFUN_{x}_DIR')for x in('INPUT','OUTPUT')];n,=os.listdir(s)
open(d+'/'+n[:-3]+'.out','w').write(str(sum(map(int,re.split(r'took=(\d{1,30})ms',open(s+'/'+n).read())[1::2]))))
