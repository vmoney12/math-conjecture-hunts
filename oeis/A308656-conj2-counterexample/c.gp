\\ count (a,b,c,d) with n = (2^a*9^b)^2 + c*(4*c+1) + d*(3*d+1)/2; d is unique given r, via 24r+1 = (6d+1)^2
cnt(n)={my(r=0,K=sqrtint(n)+2,m,t);
 for(a=0,logint(n,4)+1, for(b=0,logint(n,81)+1, my(p=(2^a*9^b)^2); if(p>n,break); m=n-p;
   for(c=-K,K, my(f=c*(4*c+1)); if(f>m,next); t=24*(m-f)+1; if(issquare(t), r++))));
 r}
print(vector(10,n,cnt(n)));
print([cnt(235644513),cnt(235644514),cnt(235644515)]);
\\ the 3u^2+2v^2 view: 48(n-P)+5 for each P
n=235644514; v=List(); for(a=0,15,for(b=0,5,my(p=(2^a*9^b)^2); if(p<=n, listput(v,p)))); print(#v);
for(i=1,#v, my(M=48*(n-v[i])+5); print(v[i]," ",factor(M)));
