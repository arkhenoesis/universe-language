"""Compare two tracks at the same height. A track: begin (lon1,lat1,h1), end (lon2,lat2,h2), time t of the begin.
Fixed before any pair was judged: the height for the comparison is the middle of the common range of heights;
if there is none, the middle of the gap (both lines extended)."""
import numpy as np
A, F = 6378.137, 1/298.257223563
def ecef(lon, lat, h):
    lo, la = np.radians(lon), np.radians(lat); e2 = F*(2-F); N = A/np.sqrt(1-e2*np.sin(la)**2)
    return np.stack([(N+h)*np.cos(la)*np.cos(lo), (N+h)*np.cos(la)*np.sin(lo), (N*(1-e2)+h)*np.sin(la)], -1)
def height(p):
    """height above the ellipsoid, good to metres"""
    x, y, z = p[..., 0], p[..., 1], p[..., 2]; e2 = F*(2-F); r = np.hypot(x, y); la = np.arctan2(z, r*(1-e2))
    for _ in range(4):
        N = A/np.sqrt(1-e2*np.sin(la)**2); h = r/np.cos(la)-N; la = np.arctan2(z, r*(1-e2*N/(N+h)))
    return r/np.cos(la)-A/np.sqrt(1-e2*np.sin(la)**2)
def at(p, q, h1, h2, h):
    """point of the line p-q at height h; f is the share of the way (0 begin, 1 end)"""
    with np.errstate(all='ignore'):
        f = (h1-h)/(h1-h2)
        for _ in range(4):
            x = p+(q-p)*f[..., None]; f = f+(height(x)-h)/(h1-h2)
    return p+(q-p)*f[..., None], f
def compare(a, b):
    """a, b: dicts of arrays lon1 lat1 h1 lon2 lat2 h2 t dur. Returns distance at the same height (km), its height,
    the listed time difference (s), the time difference at that height (s), the distances of begins and of ends, the angle of the tracks"""
    P, Q = ecef(a['lon1'], a['lat1'], a['h1']), ecef(a['lon2'], a['lat2'], a['h2'])
    R, S = ecef(b['lon1'], b['lat1'], b['h1']), ecef(b['lon2'], b['lat2'], b['h2'])
    top, low = np.minimum(a['h1'], b['h1']), np.maximum(a['h2'], b['h2']); h = (top+low)/2
    X, f = at(P, Q, a['h1'], a['h2'], h); Y, g = at(R, S, b['h1'], b['h2'], h)
    n = lambda v: v/np.linalg.norm(v, axis=-1, keepdims=True)
    with np.errstate(all='ignore'):
        ang = np.degrees(np.arccos(np.clip((n(Q-P)*n(S-R)).sum(-1), -1, 1)))
    return dict(d=np.linalg.norm(X-Y, axis=-1), h=h, common=top-low, dt=b['t']-a['t'], dth=(b['t']+g*b['dur'])-(a['t']+f*a['dur']),
                dbeg=np.linalg.norm(P-R, axis=-1), dend=np.linalg.norm(Q-S, axis=-1), ang=ang)
if __name__ == '__main__':  # test on invented tracks
    p, q = ecef(138., 36., 100.), ecef(138.3, 36.1, 70.); print('height back', height(p), height(q))
    # the same track, the second camera saw only the lower part from f=.5
    m = p+.5*(q-p); hm = float(height(m)); lon = np.degrees(np.arctan2(m[1], m[0])); import math
    la = math.atan2(m[2], math.hypot(m[0], m[1])*(1-F*(2-F)))
    for _ in range(5):
        N = A/math.sqrt(1-F*(2-F)*math.sin(la)**2); la = math.atan2(m[2], math.hypot(m[0], m[1])*(1-F*(2-F)*N/(N+hm)))
    z = lambda *v: dict(zip(('lon1','lat1','h1','lon2','lat2','h2','t','dur'), [np.array([float(x)]) for x in v]))
    a = z(138., 36., 100., 138.3, 36.1, 70., 0, 1.); b = z(lon, math.degrees(la), hm, 138.3, 36.1, 70., .5, .5); print({k: v.round(4).tolist() for k, v in compare(a, b).items()})
    b = z(138.05, 36., 100., 138.35, 36.1, 70., 0, 1.); print('moved by 0.05 deg east:', {k: v.round(4).tolist() for k, v in compare(a, b).items()})
