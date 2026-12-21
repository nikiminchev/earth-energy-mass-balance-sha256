import csv
from datetime import date
from pathlib import Path
import unittest
from src.iers_benchmark import bulletin, final_b, mjd_day, HORIZONS, ISSUES
from src.forecast import Pair, score

ROOT=Path(__file__).resolve().parents[1]
BULLETIN="""2 January 2025 Vol. XXXVIII No. 001
COMBINED EARTH ORIENTATION PARAMETERS:
IERS Rapid Service
25 1 1 60676 0.1 0.01 0.2 0.01 0.03 0.01
25 1 2 60677 0.2 0.01 0.3 0.01 0.04 0.01
IERS Final Values
PREDICTIONS:
2025 1 3 60678 0.3 0.4 0.05
These predictions are based on all announced leap seconds.
"""

class IERSBenchmarkTests(unittest.TestCase):
    def test_bulletin(self):
        issue,last,vals,preds=bulletin(BULLETIN,1)
        self.assertEqual(issue,date(2025,1,2))
        self.assertEqual(last,issue)
        self.assertEqual(vals,(0.2,0.3,0.04))
        self.assertEqual(preds[date(2025,1,3)],(0.3,0.4,0.05))
        with self.assertRaises(ValueError):
            bulletin(BULLETIN,5)
        with self.assertRaises(ValueError):
            bulletin(BULLETIN.replace('60678','60679'),1)
    def test_final_b_fields(self):
        line='25 1 3 60678.00'+' '*119+f'{.142301:10.6f}{.304928:10.6f}{.0463402:11.7f}'
        self.assertEqual(final_b([line])[date(2025,1,3)],(.142301,.304928,.0463402))
        self.assertEqual(final_b([line[:134]+' '*31]),{})
        self.assertEqual(mjd_day(60678),date(2025,1,3))
    def test_saved_pairs_and_scores(self):
        with (ROOT/'data/iers_2025_pairs.csv').open() as f:
            rows=list(csv.DictReader(f))
        self.assertEqual(len(rows),len(ISSUES)*len(HORIZONS)*3)
        seen=set()
        pairs=[]
        for r in rows:
            issue,target,last=(date.fromisoformat(r[k]) for k in ('issue_date','target_date','rapid_epoch'))
            h=int(r['horizon_days'])
            self.assertEqual((target-issue).days,h)
            self.assertLessEqual(last,issue)
            key=(r['quantity'],issue,target)
            self.assertNotIn(key,seen);seen.add(key)
            pairs.append(Pair(r['quantity'],h,*(float(r[k]) for k in ('persistence','iers_a','iers_b'))))
        calculated=score(pairs)
        with (ROOT/'data/iers_2025_scores.csv').open() as f:
            saved=list(csv.reader(f))[1:]
        self.assertEqual(len(calculated),15)
        for actual, expected in zip(calculated,saved):
            self.assertEqual([format(x,'.9g') if isinstance(x,float) else str(x) for x in actual],expected)
