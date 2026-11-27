\\ Second path for A301534 in PARI: test each m = p - 15*2^z with qfbsolve(Qfb(1,0,3), m, 3)
\\ (flag 3: all solutions, primitive or not). m = 0 cannot occur since p is prime and > 15.
r(m) = #qfbsolve(Qfb(1,0,3), m, 3) > 0;
hits(p) = {my(t=15,c=0); while(t<p, c+=r(p-t); t*=2); c};
{foreach([43394007823, 44172408919, 46796931343], p, print(p, " isprime: ", isprime(p), "  p%12: ", p%12, "  z values that work: ", hits(p), "  (z values tried: ", #select(z->15*2^z<p,[0..60]), ")"));}
\\ sanity: a few nearby primes == 7 mod 12 must work
{foreach([43394007823, 44172408919, 46796931343], p, my(q=p+12, k=0); while(k<5, if(isprime(q), print("  nearby ", q, ": ", hits(q)); k++); q+=12));}
