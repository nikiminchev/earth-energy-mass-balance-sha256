import csv
import math
import unittest
from pathlib import Path
from src.balance import (
    AREA, C, YEAR, BoundaryLedger, equivalent_mass_kg, retained_mass_kg,
    global_flux_power_w, planetary_radiative_power_w, site_albedo_power_w,
    one_box_mass_kg, evaluate,
)


class BalanceTests(unittest.TestCase):
    def test_exact_c(self):
        self.assertEqual(C, 299792458)

    def test_battery_micrograms(self):
        self.assertAlmostEqual(equivalent_mass_kg(100 * 3.6e6) * 1e9, 4.00554, places=4)

    def test_year_tw(self):
        self.assertAlmostEqual(retained_mass_kg(1e12, YEAR), 351.10, delta=.1)

    def test_global_area_and_flux(self):
        self.assertAlmostEqual(AREA, 5.10064e14, delta=1e10)
        self.assertAlmostEqual(retained_mass_kg(global_flux_power_w(1), YEAR) / 1000, 179.1, delta=.2)

    def test_historical_bounds(self):
        results = [retained_mass_kg(global_flux_power_w(v), YEAR) / 1000 for v in (.52, .79, 1.06)]
        for actual, expected in zip(results, (93.1, 141.5, 189.8)):
            self.assertAlmostEqual(actual, expected, delta=.3)

    def test_closed_internal_conversion(self):
        self.assertEqual(BoundaryLedger().mass_change_kg(YEAR), 0)

    def test_balanced_radiation(self):
        self.assertEqual(BoundaryLedger(em_in_w=2e17, em_out_w=2e17).mass_change_kg(YEAR), 0)
        self.assertAlmostEqual(planetary_radiative_power_w(340, .3, 238), 0, delta=1)

    def test_mass_and_energy_flows(self):
        ledger = BoundaryLedger(material_in_kg_s=2, material_out_kg_s=3,
                                em_in_w=C**2, em_out_w=C**2/2,
                                external_work_net_w=C**2/4,
                                other_radiation_net_w=-C**2/4)
        self.assertAlmostEqual(ledger.mass_change_kg(10), -5)

    def test_site_albedo_reversal(self):
        a = site_albedo_power_w(1e11, 200, .25, .15, .6)
        b = site_albedo_power_w(1e11, 200, .15, .25, .6)
        self.assertAlmostEqual(a, 1.2e12, delta=1)
        self.assertEqual(a, -b)

    def test_one_box_zero_feedback(self):
        self.assertAlmostEqual(one_box_mass_kg(1, 1e8, 0, YEAR),
                               retained_mass_kg(AREA, YEAR))

    def test_one_box_saturation(self):
        mass = one_box_mass_kg(1, 1e8, 1, YEAR*10000)
        self.assertAlmostEqual(mass, equivalent_mass_kg(AREA*1e8))
        self.assertLess(one_box_mass_kg(1, 1e8, 1, YEAR), retained_mass_kg(AREA, YEAR))

    def test_invalid_inputs(self):
        for call in [lambda: retained_mass_kg(1, -1), lambda: equivalent_mass_kg(math.nan),
                     lambda: site_albedo_power_w(1, 1, 1.1, .2, 1),
                     lambda: BoundaryLedger(material_out_kg_s=-2).mass_change_kg(1),
                     lambda: one_box_mass_kg(1, 0, 1, 1), lambda: one_box_mass_kg(1, 1, -1, 1)]:
            with self.assertRaises(ValueError):
                call()

    def test_scenario_table(self):
        with Path("data/scenarios.csv").open(newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len({r['id'] for r in rows}), len(rows))
        for row in rows:
            self.assertTrue(math.isfinite(evaluate(row)), row['id'])

    def test_source_register(self):
        with Path("data/energy_sources.csv").open(newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        self.assertGreaterEqual(len(rows), 50)
        self.assertEqual(len({r['id'] for r in rows}), len(rows))
        for row in rows:
            self.assertNotIn(None, row)
            self.assertTrue(all(row.values()), row)


if __name__ == "__main__":
    unittest.main()
