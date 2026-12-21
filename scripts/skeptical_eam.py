"""Descriptive leave-one-origin-out sensitivity; not confidence intervals."""
import csv
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]

def sensitivity(rows):
    for h in (1,3,5):
        cases=[x for x in rows if int(x['horizon_days'])==h]
        for field in ('persistence_s','linear_s','iers_a_s'):
            d=[1000*(abs(float(x['eam_proxy_s'])-float(x['iers_b_s']))-
                     abs(float(x[field])-float(x['iers_b_s']))) for x in cases]
            loo=[mean(d[:i]+d[i+1:]) for i in range(len(d))]
            yield h,field,len(d),sum(x<0 for x in d),mean(d),min(loo),max(loo)

if __name__=='__main__':
    with (ROOT/'data/eam_pilot_cases.csv').open() as f:
        rows=list(csv.DictReader(f))
    import sys
    writer=csv.writer(sys.stdout,lineterminator='\n')
    writer.writerow(('horizon_days','baseline','n','proxy_wins','mean_error_difference_ms','leave_one_origin_out_min_ms','leave_one_origin_out_max_ms'))
    for row in sensitivity(rows):
        writer.writerow([format(x,'.9g') if isinstance(x,float) else x for x in row])
