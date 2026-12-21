import math
import unittest
from src.spatial import C, M, R, I_Z, T, energy_mass, position, moments

class SpatialTests(unittest.TestCase):
    def test_units(self):
        self.assertAlmostEqual(energy_mass(3.6e6), 4.0055402e-11, delta=1e-18)
    def test_equator(self):
        net, shift, tensor, day = moments([(1e12, position(0, 0))])
        self.assertEqual(net, 1e12)
        self.assertAlmostEqual(shift[0], 1e12 * R / M)
        self.assertAlmostEqual(tensor[2][2]/(1e12*R**2), 1.)
        self.assertAlmostEqual(day, T*1e12*R**2/I_Z)
    def test_pole(self):
        _, _, tensor, day = moments([(1e12, position(90, 0))])
        self.assertAlmostEqual(tensor[2][2], 0.)
        self.assertEqual(day, 0.)
    def test_symmetric(self):
        net, shift, tensor, day = moments([(1e12, (R,0,0)),(1e12,(-R,0,0))])
        self.assertEqual(net, 2e12)
        self.assertEqual(shift, (0.,0.,0.))
        self.assertGreater(day, 0.)
    def test_transfer_zero_net_but_nonzero_moments(self):
        net, shift, tensor, day = moments([(-1e12,(0,0,R)),(1e12,(R,0,0))])
        self.assertEqual(net, 0.)
        self.assertGreater(day, 0.)
        self.assertNotEqual(shift, (0.,0.,0.))
        self.assertAlmostEqual(sum(tensor[i][i] for i in range(3)),0.)
    def test_reversal(self):
        cells = [(1e12,position(45,45)),(-1e12,position(-45,0))]
        a = moments(cells); b = moments([(-m,r) for m,r in cells])
        self.assertEqual(a[1],tuple(-v for v in b[1]))
        self.assertEqual(a[2],tuple(tuple(-v for v in row) for row in b[2]))
    def test_off_diagonal(self):
        _, _, tensor, _ = moments([(1.,(1.,2.,3.))])
        self.assertEqual(tensor,((13.,-2.,-3.),(-2.,10.,-6.),(-3.,-6.,5.)))
