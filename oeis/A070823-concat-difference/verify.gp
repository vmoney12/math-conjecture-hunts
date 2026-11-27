\\ independent check: a(n+2) = |x*(10^len(y)-1) - y*(10^len(x)-1)| with x=a(n+1), y=a(n) (concat difference), len(0)=1
len(x) = if(x==0, 1, #digits(x));
f() = {
  my(a = vector(25)); a[1] = 0; a[2] = 1;
  for (n = 3, 25, my(x = a[n-1], y = a[n-2]); a[n] = abs(x*(10^len(y)-1) - y*(10^len(x)-1)));
  print("a(12) matches page: ", a[12] == 33753325643335988898828779215425644588407139004473126805509723691755094884662752129);
  for (n = 3, 25, print(n, " len ", len(a[n]), " v13=", valuation(a[n],13), " v7=", valuation(a[n],7), " v11=", valuation(a[n],11), " v5=", valuation(a[n],5)));
  my(c = a[20] / 13^2); print("a(20)/169 integer: ", type(c) == "t_INT", "  a(20) mod 169 = ", a[20] % 169);
};
f();
quit;
