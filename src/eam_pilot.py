"""Exploratory axial EAM integration from archived GFZ products.

Not a source-resolved EEMB forecast. Archive headers are checked against the
IERS issue date, but authentic historical byte vintages are not guaranteed.
"""
import argparse
import csv
from datetime import date, timedelta
import hashlib
import math
from pathlib import Path
import re
from src.iers_benchmark import bulletin, final_b, ISSUES, EPOCH
from src.forecast import Pair, score

PREFIX = {'AAM':'AAM_v1.0_03h', 'OAM':'OAM_v1.0_03h',
          'HAM':'HAM_v1.2_24h', 'SLAM':'SLAM_v1.2_24h'}
HORIZONS = (1, 3, 5)
SECONDS = 86400
URL = 'https://rz-vm480.gfz.de/files/ESMGFZ/EAM/archive_forecast/'


def parse_eam(path, family, nominal):
    """Daily means of dimensionless axial matter and motion excitation."""
    s = path.read_text(encoding='ascii')
    header = re.search(r'^Issue date\s*:\s*(\d{4}-\d{2}-\d{2})\s*$',s,re.M)
    if not header or f'({family})' not in s or 'dimensionless earth rotation excitation functions' not in s:
        raise ValueError(f'wrong EAM header: {path}')
    issued = date.fromisoformat(header[1])
    if issued < nominal:
        raise ValueError('issue date earlier than nominal start')
    hours = set(range(0,24,3)) if family in ('AAM','OAM') else {12}
    rows = {}
    for line in s.splitlines():
        p = line.split()
        if len(p)<5 or len(p[0])!=4 or not all(v.isdigit() for v in p[:4]):
            continue
        if len(p) != (8 if family=='SLAM' else 11):
            raise ValueError('unexpected EAM columns')
        d = date(*map(int,p[:3])); h=int(p[3])
        if h not in hours or abs(float(p[4])-((d-EPOCH).days+h/24))>0.00051:
            raise ValueError('invalid EAM epoch')
        key = (d,h)
        vals=tuple(map(float,p[5:]))
        if key in rows or not all(map(math.isfinite,vals)):
            raise ValueError('duplicate/nonfinite EAM value')
        rows[key]=(vals[2],0.0 if family=='SLAM' else vals[5])
    days={d for d,h in rows}
    expected={nominal+timedelta(days=i) for i in range(10)}
    if days!=expected or set(rows)!={(d,h) for d in expected for h in hours}:
        raise ValueError('incomplete ten-day EAM forecast')
    return issued,{d:tuple(math.fsum(rows[d,h][i] for h in hours)/len(hours)
                          for i in (0,1)) for d in days}


def rapid_ut1(text):
    section=text.split('COMBINED EARTH ORIENTATION PARAMETERS:',1)[1].split('PREDICTIONS:',1)[0].split('IERS Final Values',1)[0]
    rows={}
    for line in section.splitlines():
        p=line.split()
        if len(p)==10 and all(v.isdigit() for v in p[:4]):
            d=date(2000+int(p[0]),int(p[1]),int(p[2]))
            if (d-EPOCH).days!=int(p[3]) or d in rows:
                raise ValueError('invalid rapid row')
            rows[d]=float(p[8])
    return rows


def axial_prediction(anchor, prior, last, target, series):
    """Hold observed previous-day slope; add forecast excitation differences.

    chi3 = delta LOD / 86400 = -d(UT1-TAI)/dt.
    The forecast on the previous interval anchors the fluid correction;
    no fitted coefficient. Valid only on intervals without leap-second steps.
    """
    days=(target-last).days
    if days<=0:
        raise ValueError('nonpositive lead')
    base=anchor+days*(anchor-prior)
    ref=series[last-timedelta(days=1)]
    delta=math.fsum(series[last+timedelta(days=i)]-ref for i in range(days))
    return base,base-SECONDS*delta


def evaluate(eam_dir, iers_dir):
    with (iers_dir/'finals2000A.all').open(encoding='ascii') as f:
        truth=final_b(f)
    sources=[]; exclusions=[]; cases=[]
    for n in ISSUES:
        raw=(iers_dir/f'bulletina-xxxviii-{n:03}.txt').read_text(encoding='ascii')
        issue,last,_,forecasts=bulletin(raw,n)
        nominal=issue-timedelta(days=3)
        components={}; dates={}
        for family,prefix in PREFIX.items():
            name=f'ESMGFZ_{prefix}_{nominal:%Y}_{nominal.timetuple().tm_yday:03}F.asc'
            path=eam_dir/name
            issued,series=parse_eam(path,family,nominal)
            dates[family]=issued;components[family]=series
            b=path.read_bytes()
            sources.append((issue,family,name,URL+name,nominal,issued,
                            '2026-12-21',len(b),hashlib.sha256(b).hexdigest(),
                            'eligible_header' if issued<issue else 'late_header'))
        late=[f for f,d in dates.items() if d>=issue]
        if late:
            exclusions.append((issue,'issue date not strictly before IERS origin: '+','.join(late)))
            continue
        rapid=rapid_ut1(raw)
        prior=rapid[last-timedelta(days=1)]
        total={d:math.fsum(x for family in PREFIX for x in components[family][d])
               for d in components['AAM']}
        for h in HORIZONS:
            target=issue+timedelta(days=h)
            linear,candidate=axial_prediction(rapid[last],prior,last,target,total)
            cases.append((issue,target,last,h,max(dates.values()),rapid[last],
                          linear,candidate,forecasts[target][2],truth[target][2]))
    return cases,sources,exclusions


def write_csv(path,columns,rows):
    with path.open('w',newline='',encoding='utf8') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(columns);w.writerows(rows)


def run(eam_dir,iers_dir,out):
    cases,sources,exclusions=evaluate(eam_dir,iers_dir)
    out.mkdir(parents=True,exist_ok=True)
    write_csv(out/'eam_pilot_cases.csv',('issue_date','target_date','rapid_epoch','horizon_days','latest_eam_header_issue','persistence_s','linear_s','eam_proxy_s','iers_a_s','iers_b_s'),cases)
    write_csv(out/'eam_pilot_sources.csv',('iers_issue','family','filename','source_url','nominal_start','header_issue','retrieved_utc_date','bytes','sha256','header_status'),sources)
    write_csv(out/'eam_pilot_exclusions.csv',('issue_date','reason'),exclusions)
    grouped=[]
    for label,i in (('persistence',5),('linear',6),('IERS_A',8)):
        for row in score(Pair('UT1-UTC',r[3],r[i],r[7],r[9]) for r in cases):
            grouped.append([label]+[format(x,'.9g') if isinstance(x,float) else x for x in row])
    write_csv(out/'eam_pilot_scores.csv',('baseline','quantity','unit','horizon_days','n','baseline_mae','eam_proxy_mae','baseline_rmse','eam_proxy_rmse','baseline_bias','eam_proxy_bias','mae_skill'),grouped)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('eam_dir',type=Path);p.add_argument('iers_dir',type=Path);p.add_argument('output_dir',type=Path)
    a=p.parse_args();run(a.eam_dir,a.iers_dir,a.output_dir)
