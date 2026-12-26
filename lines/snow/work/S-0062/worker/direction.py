"""Direction of time from one practice star with drifting subpulses. Prints the period of the drift and whether light moves to earlier or later phase as the pulse index grows. usage: direction.py FILES"""
import sys,os
sys.path.append(os.path.expanduser('~/.local/lib/python3.10/site-packages'))
import numpy as np
for f in sys.argv[1:]:
    d=np.load(f)['dat'][:,0].astype(float); p=d.mean(0); n=p.size; k=int(np.argmax(p)); w=n//12
    on=np.arange(k-w,k+w)%n; x=d[:,on]-np.median(d,1)[:,None]; q=x.mean(0); u=q>.1*q.max(); x=x[:,u]; x=x-x.mean(0)
    F=np.fft.rfft2(x*np.hanning(x.shape[0])[:,None],s=(x.shape[0],256)); P=np.abs(np.fft.fft2(x*np.hanning(x.shape[0])[:,None],s=(x.shape[0],256)))**2
    N=x.shape[0]; ft=np.fft.fftfreq(N); s=(ft>.05); fp=np.fft.fftfreq(256); 
    a=P[s][:,(fp>0)&(fp<.2)]; b=P[s][:,(fp<0)&(fp>-.2)]
    i=int(np.argmax(np.maximum(a.sum(1),b.sum(1))))
    # ridge exp(i2pi(ft*k+fp*x)): ft*fp<0 -> moves to LATER phase; ft*fp>0 -> to EARLIER phase as index grows
    print(os.path.basename(f),'P3 %.2f pulses'%(1/ft[s][i]),'power toward earlier phase %.3g, later %.3g at the peak; ratio %.2f'%(a[i].sum(),b[i].sum(),a[i].sum()/b[i].sum()),'all f>0.05: ratio %.2f'%(a.sum()/b.sum()))
