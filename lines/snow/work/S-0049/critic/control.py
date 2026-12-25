"""Control: the same see-saw with the full Bell measurement must climb far above 6 (known: 6 sqrt2 = 8.485)."""
src=open(__file__.replace('control.py','search.py')).read().split('\nrunD()\n')[0]; exec(src)
runA('full Bell',[php,phm,psp,psm],1,300)
print('6 sqrt2 =',6*2**.5,' seconds',round(time.time()-t0))
