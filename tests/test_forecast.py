import tempfile
from pathlib import Path
import unittest
from src.forecast import Pair, score, read_pairs, FIELDS, lod_perturbation
from src.spatial import T, R, moments

class ForecastTests(unittest.TestCase):
    def test_paired_skill(self):
        row = score([Pair('LOD',1,2.,1.,0.),Pair('LOD',1,4.,2.,0.)])[0]
        self.assertEqual(row[3], 2)
        self.assertEqual(row[4:6], (3.,1.5))
        self.assertEqual(row[-1], .5)
    def test_grouping(self):
        rows = score([Pair('XP',1,2.,1.,0.), Pair('LOD',7,2.,1.,0.),
                      Pair('LOD',1,2.,1.,0.)])
        self.assertEqual([(r[0],r[2],r[3]) for r in rows],
                         [('LOD',1,1),('LOD',7,1),('XP',1,1)])
    def test_zero_baseline(self):
        self.assertIsNone(score([Pair('LOD',1,0.,1.,0.)])[0][-1])
    def test_worse(self):
        self.assertLess(score([Pair('LOD',1,1.,2.,0.)])[0][-1],0)
    def check_csv(self, lines, valid=False):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)/'data.csv'
            p.write_text(','.join(FIELDS)+'\n'+'\n'.join(lines)+'\n')
            if valid:
                self.assertEqual(len(read_pairs(p)),len(lines))
            else:
                with self.assertRaises(ValueError):
                    read_pairs(p)
    def test_input_checks(self):
        good='LOD,s,2000-01-02,2000-01-03,2000-01-01,2000-02-01,1,2,3'
        self.check_csv([good],True)
        self.check_csv([good,good])
        self.check_csv([good.replace('2000-01-01','2000-01-02')])
        self.check_csv([good.replace('2000-02-01','2000-01-01')])
        self.check_csv([good.replace('LOD,s','LOD,ms')])
        self.check_csv([good.replace(',1,2,3',',nan,2,3')])
        self.check_csv([])
    def test_rigid_limit(self):
        cells=[(1e12,(R,0,0)),(-1e12,(0,0,R))]
        self.assertEqual(lod_perturbation(cells),moments(cells)[3])
        self.assertAlmostEqual(lod_perturbation([],1e-8),-T*1e-8)
        self.assertEqual(lod_perturbation([],0),0)
    def test_invalid_momentum(self):
        with self.assertRaises(ValueError):
            lod_perturbation([],float('inf'))
