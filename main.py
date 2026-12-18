import os,math
def pr(n):
 d,r=n-1,0
 while d%2==0:d//=2;r+=1
 for a in(2,3,5,7,11,13,17,19,23,29,31,37):
  x=pow(a,d,n)
  if x not in(1,n-1)and all((x:=x*x%n)!=n-1 for _ in range(r-1)):
   return False
 return True
def rho(n):
 for c in range(1,99):
  y,r,q,g=2,1,1,1
  while g==1:
   x=y
   for _ in range(r):y=(y*y+c)%n
   for k in range(0,r,256):
    for _ in range(min(256,r-k)):
     y=(y*y+c)%n;q=q*(x-y)%n
    g=math.gcd(q,n)
    if g>1:break
   r*=2
  if g<n:return g
def fac(n,f):
 r=math.isqrt(n)
 if r*r==n:fac(r,f);fac(r,f)
 elif pr(n):f[n]=f.get(n,0)+1
 else:d=rho(n);fac(d,f);fac(n//d,f)
C={}
def sig(x):
 if x not in C:
  n,f=x,{}
  for p in range(2,100):
   while n%p==0:f[p]=f.get(p,0)+1;n//=p
  if n>1:fac(n,f)
  C[x]=math.prod((p**(e+1)-1)//(p-1)for p,e in f.items())
 return C[x]
i=os.getenv("MAKEFUN_INPUT_DIR","/input")
o=os.getenv("MAKEFUN_OUTPUT_DIR","/output")
n=os.listdir(i)[0]
open(o+"/"+n[:-3]+".out","w").write("\n".join(str(sig(x))for x in map(int,open(i+"/"+n).read().split()[1:]))+"\n")
