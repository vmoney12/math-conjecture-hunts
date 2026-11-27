\\ A391620: brute force in PARI (forpart gives nondecreasing order; reverse to decreasing)
fs(y)={my(k=#y,c,ok);for(b=2,y[1]-1,c=b;ok=1;for(j=1,k,c=y[j]-c;if(c<2,ok=0;break));if(ok,return(1)));0};
page=[1,2,3,4,6,10,14,20,28,39,53,72,96,128,168,220,285,369,472,603,765,968,1216,1525,1901,2366,2929,3618,4450,5464,6681,8154,9918,12041,14572,17606,21210,25510,30602,36650,43792,52246,62194,73927,87700];
bad=0;
for(n=1,40,cnt=0;forpart(p=n,y=Vecrev(p);f=fs(y);if(!f,cnt++);if((!f)!=(y[#y]<4),bad++;print("MISMATCH ",n," ",y)));if(cnt!=page[n],bad++;print("COUNT ",n," ",cnt," ",page[n])));
print("PARI brute n=1..40 mismatches=",bad);
g=Ser(prod(k=1,60,1/(1-x^k))-prod(k=4,60,1/(1-x^k)),x,61);
print("GF p(n)-p_{>=4}(n) matches page n=1..45: ",vector(45,n,polcoeff(g,n))==page);
quit
