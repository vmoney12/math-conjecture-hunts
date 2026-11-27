# Second code path for the big graph: the float evaluator (approx.py: exact sums for short runs,
# Euler-Maclaurin and Gauss-Legendre quadrature for long ones), compared with the interval results.
import numpy as np
from approx import H
M=452014454960684759774448
mods=[(('KC', 9808035516924511672450855599381145452544), 0), (('MP', 26011999094376013062209536, 1063139732), 10533467376)]
pts=np.array([0.3,0.65,0.85,0.97]); h,T=H(pts,M,mods)
for a,x,t in zip(pts,h,T): print('alpha=%.2f  float h=%.6e  h/(Sz+W)=%.4f'%(a,x,x/t))
xs=np.linspace(0.005,0.999,800); g,T=H(xs,M,mods); g=g/T
ch=[i for i in range(len(xs)-1) if np.sign(g[i])!=np.sign(g[i+1])]
print('float grid (800 points in [0.005,0.999]) sign changes:',len(ch))
for i in ch: print('  root in (%.4f, %.4f)'%(xs[i],xs[i+1]))
