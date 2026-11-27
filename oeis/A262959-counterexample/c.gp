\\ A262959 third check: n is a term iff no x>=0, y>=0, z>=1 with n = x^4 + y^2 + z(z+1)/2
ist(m)=m>=1 && issquare(8*m+1);
isterm(n)=for(x=0,sqrtint(sqrtint(n)),my(r=n-x^4);for(y=0,sqrtint(r),if(ist(r-y^2),return(0))));1;
v=select(isterm,[1..20000]);
print("count<=20000: ",#v);
print("first 50 match page: ",v[1..50]==[9,34,63,89,99,139,164,174,193,204,245,314,324,399,424,454,464,489,504,524,549,714,1049,1089,1149,1174,1439,1504,1539,1639,1714,1799,1814,1919,2164,2239,2313,2374,2414,2439,2764,2789,3079,3319,3414,3669,3774,3814,4019,4114]);
print("a(138), a(139): ",v[138]," ",v[139]);
print("terms not 3,4,5,9 mod 10 (index, term): ",select(t->!setsearch([3,4,5,9],t[2]%10),vector(#v,i,[i,v[i]])));
print("isterm(9052)=",isterm(9052),"  isterm(11808)=",isterm(11808));
quit
