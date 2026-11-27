ispal(n)={my(d=digits(n));d==Vecrev(d)};
chk(N)={my(f=factor(N),ok=ispal(N),om=0);for(i=1,#f~,om+=f[i,2];if(!ispal(f[i,1])||!isprime(f[i,1]),ok=0));print(N," pal=",ispal(N)," Omega=",om," allpal=",ok," ",f~)};
chk(2703804314134083072);
