# Where sigma>=1 enters: sign of the local symbol of -|x|^(2k), k=1/sigma, and the smallest visible failure:
# four equally spaced close contacts, matrix |i-j|^(2k): number of positive eigenvalues.
import numpy as np
from scipy.special import gamma
D=abs(np.subtract.outer(np.arange(4),np.arange(4))).astype(float)
for s in(5,2,1.2,1.05,1,.95,.8,.6):
    k=1/s;e=np.linalg.eigvalsh(D**(2*k)*(D>0));print("sigma %.2f: symbol factor %+.4f, positive eigenvalues %d (second largest %+.2e)"%(s,2*gamma(1+2*k)*np.sin(np.pi*k),(e>1e-12).sum(),e[-2]))
