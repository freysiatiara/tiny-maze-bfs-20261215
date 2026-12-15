import re
import glob
f,=glob.glob('/input/*')
for g in re.findall('\D\D+',open(f).read()):
 c=g.find('\n',1);g+='\n'*c;v=s={g.find('S')};n=0
 while g.find('E')not in s and s:s={x+k for x in s for k in(1,-1,c,-c)if g[x+k]>'#'}-v;v|=s;n+=1
 print(n if s else-1,file=open(f.replace('in','out'),'a'))