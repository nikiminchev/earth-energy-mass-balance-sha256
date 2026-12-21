import csv
from datetime import date,timedelta
from pathlib import Path
import tempfile
import unittest
from src.eam_pilot import axial_prediction,parse_eam
from src.iers_benchmark import EPOCH
from src.forecast import Pair,score

ROOT=Path(__file__).resolve().parents[1]

class EAMPilotTests(unittest.TestCase):
    def test_constant_and_sign(self):
        d=date(2025,1,1); target=d+timedelta(days=1)
        self.assertEqual(axial_prediction(.001,0,d,target,{d:1e-8,d-timedelta(days=1):1e-8}),(.002,.002))
        linear,pred=axial_prediction(0,0,d,target,{d:1e-8,d-timedelta(days=1):0})
        self.assertEqual(linear,0)
        self.assertAlmostEqual(pred,-.000864)
        with self.assertRaises(ValueError):
            axial_prediction(0,0,d,d,{})
    def test_parse_grid_and_motion(self):
        start=date(2025,1,1)
        for family in ('AAM','SLAM'):
            with tempfile.TemporaryDirectory() as tmp:
                p=Path(tmp)/'fixture.asc'
                header=f'Effective ({family})\nFile units : dimensionless earth rotation excitation functions\nIssue date : 2025-01-01\n'
                rows=[]
                for i in range(10):
                    d=start+timedelta(days=i)
                    for h in (range(0,24,3) if family=='AAM' else [12]):
                        rows.append(f'{d.year} {d.month} {d.day} {h} {(d-EPOCH).days+h/24:.3f} 0 0 1e-8'+(' 0 0 2e-8' if family=='AAM' else ''))
                p.write_text(header+'\n'.join(rows)+'\n')
                issued,series=parse_eam(p,family,start)
                self.assertEqual(issued,start)
                self.assertEqual(series[start],(1e-8,2e-8 if family=='AAM' else 0))
                p.write_text(header+'\n'.join(rows[:-1]))
                with self.assertRaises(ValueError):
                    parse_eam(p,family,start)
    def test_saved_cases_scores_and_exclusions(self):
        def read(name):
            with (ROOT/'data'/name).open() as f:
                return list(csv.DictReader(f))
        cases=read('eam_pilot_cases.csv'); sources=read('eam_pilot_sources.csv')
        exclusions=read('eam_pilot_exclusions.csv')
        self.assertEqual(len(sources),52)
        self.assertEqual({r['issue_date'] for r in exclusions},{'2025-01-02','2025-06-19'})
        self.assertEqual(len(cases),33)
        self.assertEqual(len({(r['issue_date'],r['target_date']) for r in cases}),33)
        for r in cases:
            self.assertLess(r['latest_eam_header_issue'],r['issue_date'])
            self.assertEqual((date.fromisoformat(r['target_date'])-date.fromisoformat(r['issue_date'])).days,int(r['horizon_days']))
        expected=read('eam_pilot_scores.csv')
        i=0
        for label,field in (('persistence','persistence_s'),('linear','linear_s'),('IERS_A','iers_a_s')):
            for row in score(Pair('UT1-UTC',int(r['horizon_days']),float(r[field]),float(r['eam_proxy_s']),float(r['iers_b_s'])) for r in cases):
                self.assertEqual(expected[i]['baseline'],label)
                self.assertEqual(expected[i]['mae_skill'],format(row[-1],'.9g'))
                i+=1
        self.assertEqual(i,len(expected))
