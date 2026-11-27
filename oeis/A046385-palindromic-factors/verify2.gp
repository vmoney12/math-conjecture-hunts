ispal(n)={my(d=digits(n));d==Vecrev(d)};
chk(N)={my(f=factor(N),ok=ispal(N),om=0);for(i=1,#f~,om+=f[i,2];if(!ispal(f[i,1])||!isprime(f[i,1]),ok=0));print(N," pal=",ispal(N)," Omega=",om," allpal=",ok," ",f~)};
chk(4095594495590809559080955944955904);
chk(4648913231323198464);
chk(6718359728573362633758279538176);
