# lambda1+lambda_n over n for some triangle-free strongly regular graphs (parameters -> eigenvalues)
import math
for name,(n,k,l,mu) in {'C5':(5,2,0,1),'Petersen':(10,3,0,1),'Clebsch':(16,5,0,2),'Hoffman-Singleton':(50,7,0,1),'Gewirtz':(56,10,0,2),'M22':(77,16,0,4),'Higman-Sims':(100,22,0,6)}.items():
    D=(l-mu)**2+4*(k-mu); s=((l-mu)-math.sqrt(D))/2
    print(name, n, round((k+s)/n,4))
