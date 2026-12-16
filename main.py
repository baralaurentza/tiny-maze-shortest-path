import sys,glob,os
# Revision: breadth-first layers give the shortest path.
def f(d):
 a=d.split();o=[];i=1
 for _ in range(int(a[0])):
  r,c=map(int,a[i:i+2]);g='#'.join(a[i+2:i+2+r]);i+=2+r;c+=1
  q={g.find('S')};e=g.find('E');v={*q};n=0
  while q and e not in q:
   q={y for x in q for y in(x-c,x+c,x-1,x+1)if 0<=y<len(g)and g[y]!='#'and y not in v};v|=q;n+=1
  o+=str(n if e in q else-1),
 return'\n'.join(o)
p=glob.glob('/input/*.in')
if p:
 os.makedirs('/output',exist_ok=1)
 for x in p:open('/output/'+x[7:-3]+'.out','w').write(f(open(x).read()))
else:print(f(open(sys.argv[1]).read()if sys.argv[1:]else sys.stdin.read()))
