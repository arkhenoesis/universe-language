"""Read the lists (Meteor Data Center + SonotaCo's own) into one table per year. usage: load.py DATAFOLDER
All fields are read as numbers or short text; nothing in the files is run."""
import sys, csv, numpy as np
from datetime import date
def f(x):
    try: return float(x)
    except ValueError: return np.nan
def mdc(path):
    R = list(csv.reader(open(path, encoding='utf-8', errors='replace'), delimiter=';')); h = {k: i for i, k in enumerate(R[0])}
    c = lambda k: np.array([f(r[h[k]]) for r in R[1:]])
    y = c('Yr'); mo = c('Mn'); d = c('Dayy')
    day = np.array([date(int(a), int(b), 1).toordinal()-date(int(a), 1, 1).toordinal() for a, b in zip(y, mo)])
    return dict(step=np.round((day+d)*1e5).astype(np.int64), yr=y, ra=c('RA'), era=c('delta_RA'), dec=c('DECL'), edec=c('delta_DECL'), vg=c('Vg'), evg=c('delta_Vg'),
      hb=c('HB'), he=c('HE'), cz=c('cZ'), dur=c('dur'), ls=c('LS'), iid=c('IID'), mag=c('mv'), a=c('a'), src=np.array([r[h['Ano']][:28] or 'SonotaCo' for r in R[1:]]))
def snm(path):
    R = list(csv.reader(open(path, encoding='utf-8', errors='replace'))); H = [x.strip().split('(')[0].strip() for x in R[0]]; h = {}
    for i, k in enumerate(H): h.setdefault({'lng1': 'lng1m', 'lat1': 'lat1m', 'lng2': 'lng2m', 'lat2': 'lat2m'}.get(k, k), i)
    c = lambda k: np.array([f(r[h[k]]) for r in R[1:]])
    return dict(sec=np.array([sum(int(float(a))*b for a, b in zip(r[1].strip().split(':'), (3600, 60, 1))) for r in R[1:]]), mjd=c('mjd'), sra=c('ra'), svg=c('vg'), dur=c('dur'),
      lon1=c('lng1m'), lat1=c('lat1m'), h1=c('H1'), lon2=c('lng2m'), lat2=c('lat2m'), h2=c('H2'), L=c('L'), ncam=c('Ncam'), er=c('Er'), ncamo=c('Ncam_org'),
      qc=c('Qc'), nstar=c('Nrstar'), shower=np.array([r[h['Shower']].strip()[:12] for r in R[1:]]))
if __name__ == '__main__':
    D = sys.argv[1]; tot = [0, 0]
    for y in range(2007, 2023):
        s = mdc(f'{D}/mdc/S{y%100:02d}.csv'); q = snm(f'{D}/snm/0{y%100:02d}.csv')
        n = len(s['ra']); tot[0] += n
        bad = (np.abs(s['ra']-q['sra']) > .0011)|(np.abs(s['vg']-q['svg']) > .0011) if n == len(q['sra']) else None
        w = date(y, 1, 1).toordinal()-date(1858, 11, 17).toordinal()-1
        dt = (s['step']*.864-(q['mjd']-w)*86400)
        S = dict(s); S.update({'q_'+k: v for k, v in q.items()}); line = f'{y} SonotaCo {n} own list {len(q["sra"])} rows that differ {int(bad.sum()) if bad is not None else "?"}; clock MDC-own max {np.nanmax(abs(dt)):.2f} s; year in list {sorted(set(s["yr"].astype(int).tolist()))}; missing: ' + ' '.join(f'{k}={int(np.isnan(s[k]).sum())}' for k in ('ra','dec','vg','evg','hb','he','cz') if np.isnan(s[k]).sum())
        np.savez(f'{D}/S{y}.npz', **S)
        if 2010 <= y <= 2016:
            c = mdc(f'{D}/mdc/C{y}.csv'); m = len(c['ra']); tot[1] += m; np.savez(f'{D}/C{y}.npz', **c)
            line += f' | CAMS {m} years {sorted(set(c["yr"].astype(int).tolist()))} networks {dict(zip(*[x.tolist() for x in np.unique(c["src"], return_counts=True)]))} missing: ' + ' '.join(f'{k}={int(np.isnan(c[k]).sum())}' for k in ('ra','dec','vg','evg','hb','he','cz') if np.isnan(c[k]).sum())
        print(line)
    print('SonotaCo', tot[0], 'CAMS', tot[1], 'sum', sum(tot), 'paper 914778')
