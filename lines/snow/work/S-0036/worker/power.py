"""S-0036: how often would the proposed bars be passed? And what does 'n for four errors' promise?"""
from scipy.stats import binom,norm
for p in(.6,.7,.8,.9,.95): print('bodies: true share named %.2f -> at least 16 of 20: %.3f'%(p,binom.sf(15,20,p)))
for p in(.02,.05,.1,.2,.3): print('gliders: true share called body %.2f -> at most 2 of 20: %.3f'%(p,binom.cdf(2,20,p)))
print('n that gives 4 errors on average passes a bar of 4 errors with chance %.2f; for 0.90 one needs %.2f times n: 7200 -> %.0f'%(norm.sf(0),((4+norm.ppf(.9))/4)**2,7200*((4+norm.ppf(.9))/4)**2))
