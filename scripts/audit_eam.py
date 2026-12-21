"""Nine-check release audit. Raw snapshots outside repository required.

Independently recalculates the exploratory EAM pilot using Decimal arithmetic.
A successful audit does NOT certify historical byte vintages or forecast skill.
"""
from collections import defaultdict
import csv
from datetime import date,timedelta
from decimal import Decimal as D, localcontext
import hashlib
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from src.eam_pilot import axial_prediction
from src.iers_benchmark import EPOCH

def read(name):
    with (ROOT/'data'/name).open() as f:
        return list(csv.DictReader(f))

def close(a,b,tol=D('0.00000000000001')):
    assert abs(D(str(a))-D(str(b)))<=tol,(a,b)

def pass_check(number,detail):
    print(f'{number}/9 PASS — {detail}',flush=True)

def main(eam,iers):
    sources=read('eam_pilot_sources.csv'); old=read('iers_2025_sources.csv')
    cases=read('eam_pilot_cases.csv'); exclusions=read('eam_pilot_exclusions.csv')
    scores=read('eam_pilot_scores.csv')
    # 1. Independent raw byte and size audit against recorded SHA-256.
    for directory,rows in ((eam,sources),(iers,old)):
        for r in rows:
            raw=(directory/r['filename']).read_bytes()
            assert len(raw)==int(r['bytes'])
            assert hashlib.sha256(raw).hexdigest()==r['sha256']
    pass_check(1,f'{len(sources)} GFZ + {len(old)} IERS source snapshots match SHA-256 and length')
    # 2. Read provider index and headers independently; retain modification dates.
    index=(eam/'archive.html').read_text()
    metadata=[]
    for r in sources:
        name=r['filename']
        pattern=r'href="'+re.escape(name)+r'">[^<]+</a>\s+([^\r\n]+)'
        m=re.search(pattern,index)
        assert m,name
        header=next(line.split(':',1)[1].strip() for line in (eam/name).read_text().splitlines() if line.startswith('Issue date'))
        assert header==r['header_issue']
        status='eligible_header' if header<r['iers_issue'] else 'late_header'
        assert status==r['header_status']
        metadata.append((name,m[1].strip()))
    recorded=read('eam_archive_metadata.csv')
    index_hash=hashlib.sha256((eam/'archive.html').read_bytes()).hexdigest()
    assert [(r['filename'],r['provider_index_listing']) for r in recorded]==metadata
    assert all(r['index_sha256']==index_hash for r in recorded)
    pass_check(2,'52 header dates match index entries; two late cases flagged; later server modification dates are not proof of vintage')
    # 3. Alternative parser: require exact day/hour grid, independent MJD and column checks.
    all_values={}
    for r in sources:
        family=r['family']; nominal=date.fromisoformat(r['nominal_start'])
        ns=8 if family in ('AAM','OAM') else 1
        slots=range(0,24,3) if ns==8 else (12,)
        grouped=defaultdict(list); seen=set()
        for line in (eam/r['filename']).read_text().splitlines():
            p=line.split()
            if len(p)<5 or len(p[0])!=4 or not all(v.isdigit() for v in p[:4]):
                continue
            assert len(p)==(8 if family=='SLAM' else 11)
            d=date(*map(int,p[:3]));h=int(p[3])
            assert h in slots and (d,h) not in seen;seen.add((d,h))
            assert abs(D(p[4])-D((d-EPOCH).days)-D(h)/24)<D('.00051')
            xyz=list(map(D,p[5:])); assert all(x.is_finite() for x in xyz)
            grouped[d].append(xyz[2]+(0 if family=='SLAM' else xyz[5]))
        expected={(nominal+timedelta(days=i),h) for i in range(10) for h in slots}
        assert seen==expected and all(len(v)==ns for v in grouped.values())
        all_values[r['iers_issue'],family]={d:sum(v)/len(v) for d,v in grouped.items()}
    pass_check(3,'all 52 products contain expected 10-day time grid, finite fields and matching MJD')
    # 4. Cohort completeness and no target-date leakage by header rule.
    groups=defaultdict(list)
    for r in sources: groups[r['iers_issue']].append(r)
    assert len(groups)==13 and all({r['family'] for r in group}=={'AAM','OAM','HAM','SLAM'} for group in groups.values())
    rejected={d for d,g in groups.items() if any(r['header_issue']>=d for r in g)}
    assert rejected=={r['issue_date'] for r in exclusions}=={'2025-01-02','2025-06-19'}
    assert len(cases)==33
    assert {(r['issue_date'],int(r['horizon_days'])) for r in cases}=={(d,h) for d in set(groups)-rejected for h in (1,3,5)}
    for r in cases:
        assert r['latest_eam_header_issue']==max(x['header_issue'] for x in groups[r['issue_date']])<r['issue_date']
        assert r['rapid_epoch']<=r['issue_date']
        assert (date.fromisoformat(r['target_date'])-date.fromisoformat(r['issue_date'])).days==int(r['horizon_days'])
    pass_check(4,'13 scheduled origins, 2 excluded, 11 retained × 3 horizons; matched targets complete')
    # 5. Physical sign/units and analytic limiting cases.
    t=date(2025,1,3); prev=t-timedelta(days=1)
    assert axial_prediction(0,0,t,t+timedelta(days=1),{prev:1e-8,t:1e-8})==(0,0)
    close(axial_prediction(0,0,t,t+timedelta(days=1),{prev:0,t:1e-8})[1],D('-0.000864'))
    close(axial_prediction(0,0,t,t+timedelta(days=1),{prev:0,t:-1e-8})[1],D('0.000864'))
    pass_check(5,'analytic zero-change and signed excitation tests; seconds/day conversion verified')
    # 6. Recalculate each case from raw archives without the production parser/scorer.
    truth={}
    for l in (iers/'finals2000A.all').read_text().splitlines():
        if len(l)>=165 and l[154:165].strip():
            truth[EPOCH+timedelta(days=int(D(l[7:15])))]=D(l[154:165])
    for r in cases:
        issue=date.fromisoformat(r['issue_date']);last=date.fromisoformat(r['rapid_epoch'])
        target=date.fromisoformat(r['target_date'])
        n=1+(issue-date(2025,1,2)).days//7
        text=(iers/f'bulletina-xxxviii-{n:03}.txt').read_text()
        rapid={}; pred={}
        section='none'
        for l in text.splitlines():
            if 'IERS Rapid Service'==l.strip():section='rapid'
            if 'IERS Final Values'==l.strip():section='none'
            if 'PREDICTIONS:'==l.strip():section='pred'
            if 'These predictions are based' in l:section='none'
            p=l.split()
            if section=='rapid' and len(p)==10 and all(v.isdigit() for v in p[:4]):
                rapid[EPOCH+timedelta(days=int(p[3]))]=D(p[8])
            if section=='pred' and len(p)==7 and all(v.isdigit() for v in p[:4]):
                pred[EPOCH+timedelta(days=int(p[3]))]=D(p[6])
        assert last==max(rapid) and last<=issue
        prior=last-timedelta(days=1)
        def x(d):
            return sum(all_values[r['issue_date'],f][d] for f in ('AAM','OAM','HAM','SLAM'))
        duration=(target-last).days
        linear=rapid[last]+duration*(rapid[last]-rapid[prior])
        correction=-D(86400)*sum(x(last+timedelta(days=i))-x(prior) for i in range(duration))
        for col,val in [('persistence_s',rapid[last]),('linear_s',linear),('eam_proxy_s',linear+correction),('iers_a_s',pred[target]),('iers_b_s',truth[target])]:
            close(r[col],val)
    pass_check(6,'33 cases independently recalculated from raw GFZ and IERS using Decimal arithmetic')
    # 7. Independent score arithmetic and preservation of negative result.
    for r in scores:
        field={'persistence':'persistence_s','linear':'linear_s','IERS_A':'iers_a_s'}[r['baseline']]
        eligible=[x for x in cases if x['horizon_days']==r['horizon_days']]
        n=len(eligible);assert n==int(r['n'])==11
        b=[D(x[field])-D(x['iers_b_s']) for x in eligible]
        c=[D(x['eam_proxy_s'])-D(x['iers_b_s']) for x in eligible]
        bm=sum(map(abs,b))/n; cm=sum(map(abs,c))/n
        vals=(bm,cm,(sum(x*x for x in b)/n).sqrt(),(sum(x*x for x in c)/n).sqrt(),sum(b)/n,sum(c)/n,1-cm/bm)
        for k,v in zip(('baseline_mae','eam_proxy_mae','baseline_rmse','eam_proxy_rmse','baseline_bias','eam_proxy_bias','mae_skill'),vals):
            assert abs(D(r[k])-v)<=max(D('1e-14'),abs(v)*D('1e-8')),(k,r[k],v)
        assert (D(r['mae_skill'])>0)==(r['baseline']=='persistence')
    pass_check(7,'all 9 score rows independently matched; proxy loses to linear and IERS-A at every horizon')
    # 8. Reproduce in new directory, compare bytes, then run all regressions.
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([sys.executable,'-m','src.eam_pilot',str(eam),str(iers),tmp],cwd=ROOT,check=True)
        for name in ('cases','sources','scores','exclusions'):
            f=f'eam_pilot_{name}.csv'
            assert (Path(tmp)/f).read_bytes()==(ROOT/'data'/f).read_bytes()
    subprocess.run([sys.executable,'-m','unittest','discover','-s','tests','-q'],cwd=ROOT,check=True)
    pass_check(8,'byte-identical independent rerun of four generated CSVs; all regression tests pass')
    # 9. Manifest and native Git object format.
    subprocess.run([sys.executable,'scripts/integrity.py','verify'],cwd=ROOT,check=True)
    obj=subprocess.check_output(['git','rev-parse','--show-object-format'],cwd=ROOT,text=True).strip()
    assert obj=='sha256'
    pass_check(9,'SHA-256 file manifest and native SHA-256 Git object format verified')
    print('LIMITATION: GFZ header chronology does not establish immutable historical byte vintages; not operational forecast proof.')

if __name__=='__main__':
    if not __debug__: raise SystemExit('audit requires assertions enabled (do not run python -O)')
    if len(sys.argv)!=3: raise SystemExit('usage: python3 scripts/audit_eam.py EAM_RAW_DIR IERS_RAW_DIR')
    with localcontext() as ctx:
        ctx.prec=45
        main(Path(sys.argv[1]).resolve(),Path(sys.argv[2]).resolve())
