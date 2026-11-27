fO(k)=k*(k+1)
fT(k)=k*(k+1)/2
fQ(k)=1+k*(k+1)/2
vals(f,n)=my(v=List(),k=1,A);while(1,A=primepi(f(k));if(A>n,break);listput(v,A);k++);Vec(v)
cnt(n,f,g)=my(A=vals(f,n),B=vals(g,n),c=0,s=Set(B),j);for(i=1,#A,for(j=1,#B,if(A[i]+B[j]==n,c++)));c
print("O T 51156: ",cnt(51156,fO,fT)," 502078: ",cnt(502078,fO,fT));
print("T Q 241540: ",cnt(241540,fT,fQ)," 350366: ",cnt(350366,fT,fQ), " 241539: ",cnt(241539,fT,fQ));
