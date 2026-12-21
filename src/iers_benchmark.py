"""Reproduce the 2025 IERS operational-vs-persistence pilot from local raw files.

No EEMB forecast is generated. The input snapshots are not downloaded here.
"""
import argparse
import csv
from datetime import date, datetime, timedelta
from pathlib import Path
import math
import re
from src.forecast import Pair, score

EPOCH = date(1858, 11, 17)
HORIZONS = (1, 3, 7, 14, 30)
QUANTITIES = ('XP', 'YP', 'UT1-UTC')
ISSUES = tuple(range(1, 50, 4))
FIELDS = ('quantity','unit','issue_date','target_date','rapid_epoch',
          'horizon_days','persistence','iers_a','iers_b')


def mjd_day(mjd):
    return EPOCH + timedelta(days=int(mjd))


def finite(values):
    result = tuple(float(v) for v in values)
    if not all(math.isfinite(v) for v in result):
        raise ValueError('nonfinite value')
    return result


def bulletin(text, expected_issue):
    header = re.search(r'^\s*(\d{1,2} [A-Za-z]+ \d{4})\s+Vol\. XXXVIII No\. (\d{3})\s*$', text, re.M)
    if not header or int(header[2]) != expected_issue:
        raise ValueError('wrong bulletin')
    issue = datetime.strptime(header[1], '%d %B %Y').date()
    if issue != date(2025, 1, 2) + timedelta(weeks=expected_issue-1):
        raise ValueError('unexpected issue date')
    # The rapid table is bounded by the prediction heading; it may include
    # a separate IERS Final Values section (7 vs 10 columns).
    rapid_section = text.split('COMBINED EARTH ORIENTATION PARAMETERS:',1)[1].split('PREDICTIONS:',1)[0].split('IERS Final Values',1)[0]
    rapid = {}
    for line in rapid_section.splitlines():
        p = line.split()
        if len(p) == 10 and all(v.isdigit() for v in p[:4]):
            d = date(2000+int(p[0]),int(p[1]),int(p[2]))
            if d != mjd_day(p[3]) or d > issue or d in rapid:
                raise ValueError('invalid rapid date')
            rapid[d] = finite((p[4],p[6],p[8]))
    if not rapid:
        raise ValueError('no rapid rows')
    last = max(rapid)
    predictions = {}
    section = text.split('PREDICTIONS:',1)[1].split('These predictions are based',1)[0]
    for line in section.splitlines():
        p = line.split()
        if len(p) == 7 and all(v.isdigit() for v in p[:4]):
            d = date(int(p[0]),int(p[1]),int(p[2]))
            if d != mjd_day(p[3]) or d <= last or d in predictions:
                raise ValueError('invalid prediction date')
            predictions[d] = finite(p[4:])
    return issue, last, rapid[last], predictions


def final_b(lines):
    out = {}
    for line in lines:
        if len(line.rstrip('\r\n')) < 165:
            continue
        fields = (line[134:144],line[144:154],line[154:165])
        if not all(v.strip() for v in fields):
            continue  # no final-B target: never substitute Bulletin A
        mjd = float(line[7:15])
        if mjd != int(mjd):
            raise ValueError('non-midnight row')
        d = mjd_day(mjd)
        if d.month != int(line[2:4]) or d.day != int(line[4:6]) or d.year % 100 != int(line[:2]) or d in out:
            raise ValueError('invalid or duplicate reference date')
        out[d] = finite(fields)
    return out


def evaluate(raw_dir):
    with (raw_dir/'finals2000A.all').open(encoding='ascii') as f:
        truth = final_b(f)
    for n in ISSUES:
        p = raw_dir/f'bulletina-xxxviii-{n:03}.txt'
        issue, last, persist, forecasts = bulletin(p.read_text(encoding='ascii'), n)
        for h in HORIZONS:
            target = issue + timedelta(days=h)
            if target not in forecasts or target not in truth:
                raise ValueError(f'missing matched case {issue} {target}')
            for i, qty in enumerate(QUANTITIES):
                yield (qty, 's' if qty == 'UT1-UTC' else 'arcsec', issue,
                       target,last,h,persist[i],forecasts[target][i],truth[target][i])


def write_results(raw_dir, output):
    rows = list(evaluate(raw_dir))
    pairs = [Pair(r[0],r[5],r[6],r[7],r[8]) for r in rows]
    output.mkdir(parents=True,exist_ok=True)
    with (output/'iers_2025_pairs.csv').open('w',newline='',encoding='utf8') as f:
        writer=csv.writer(f,lineterminator='\n'); writer.writerow(FIELDS)
        writer.writerows(rows)
    with (output/'iers_2025_scores.csv').open('w',newline='',encoding='utf8') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(('quantity','unit','horizon_days','n','persistence_mae',
                    'iers_a_mae','persistence_rmse','iers_a_rmse',
                    'persistence_bias','iers_a_bias','mae_skill'))
        for row in score(pairs):
            w.writerow([format(x,'.9g') if isinstance(x,float) else
                        'undefined' if x is None else x for x in row])


if __name__ == '__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('raw_dir',type=Path)
    p.add_argument('output_dir',type=Path)
    a=p.parse_args()
    write_results(a.raw_dir,a.output_dir)
