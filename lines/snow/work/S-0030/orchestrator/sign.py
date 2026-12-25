"""Sign check: far lamps fainter raise the tilt e just as lost light does. Limit on lost light (one-sided 95 %, simple Gauss, cut at zero loss)."""
from math import log10,log
from scipy.stats import norm
L=5*log10(1.934/1.295)
print("0.1 of tilt = %.3f mag between z 0.295 and 0.934; a step of 0.13 mag = a ruler longer by %.1f percent"%(.1*L,100*(10**(.13/5)-1)))
def lim(e,s): # posterior e>0 flat, 95 %
    a=norm.cdf(-e/s); return max(0,e+s*norm.ppf(a+.95*(1-a)))
for n,e,s in (("Pantheon+",-.061,.060),("Union3",.006,.052),("DES-Dovekie",.009,.043)):
    print("%-12s"%n," ; ".join("%s: %.0f%%"%(w,100*(1-10**(-lim(e-d,s)*L/2.5))) for w,d in (("lamps equal",0),("far lamps fainter by tilt 0.10",.10),("far lamps brighter by 0.10",-.10))))
