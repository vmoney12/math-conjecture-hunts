\\ A272336 (ii), (a,b) = (1,60): every representation n = x^2+y^2+z^2+w^2 (x,y,z,w >= 0), test whether x^4 + 60*y^3*z is a square
chk(n,a,b)=my(c=0,t=0);for(x=0,sqrtint(n),for(y=0,sqrtint(n-x^2),for(z=0,sqrtint(n-x^2-y^2),my(r=n-x^2-y^2-z^2);if(issquare(r),t++;if(issquare(a*x^4+b*y^3*z),c++)))));[t,c];
print("39063 = ",factor(39063));
print("(1,60) at 39063: [representations, good ones] = ",chk(39063,1,60));
print("(1,60) at 39062 and 39064: ",chk(39062,1,60)[2]>0," ",chk(39064,1,60)[2]>0);
print("(1,60) at 156252 = 4*39063: ",chk(156252,1,60));
print("x,y,z odd => x^4+60y^3z mod 8 values: ",Set(vector(4096,k,my(x=2*((k-1)%16)+1,y=2*(((k-1)\16)%16)+1,z=2*((k-1)\256)+1);(x^4+60*y^3*z)%8)));
quit
