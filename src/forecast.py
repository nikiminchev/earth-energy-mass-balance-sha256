"""Experimental paired forecast evaluation and idealized LOD perturbation.

The evaluator has no external data dependencies. Input must contain predictions
actually available as of issue time; date checks cannot prove provenance.
"""
import argparse
import csv
from collections import defaultdict
from datetime import date
import math
from dataclasses import dataclass

from src.spatial import moments, T

UNITS = {'LOD': 's', 'UT1-UTC': 's', 'XP': 'arcsec', 'YP': 'arcsec'}
FIELDS = ('quantity', 'unit', 'issue_date', 'target_date', 'inputs_as_of',
          'truth_release_date', 'baseline', 'candidate', 'observed')


def lod_perturbation(cells, relative_axial_momentum_change=0.0):
    """Approximate change in seconds; not an operational EOP forecast.

    Momentum change here means change of the solid Earth's axial spin
    angular momentum divided by its reference value, consistently accounting
    for exchange with fluids/external torques; not a second mass term.
    """
    if not math.isfinite(relative_axial_momentum_change):
        raise ValueError('nonfinite angular momentum fraction')
    cells = list(cells)
    if any(not math.isfinite(m) or len(r) != 3 or
           not all(math.isfinite(x) for x in r) for m, r in cells):
        raise ValueError('invalid mass/position')
    return moments(cells)[3] - T * relative_axial_momentum_change


@dataclass(frozen=True)
class Pair:
    quantity: str
    horizon: int
    baseline: float
    candidate: float
    observed: float


def read_pairs(path):
    """Read one fixed model/baseline/product configuration per file.

    Dates are UTC days; input availability must precede the issuance day
    conservatively (same-day products need a timestamp-aware adapter).
    """
    pairs = []
    seen = set()
    with open(path, newline='', encoding='utf-8') as stream:
        reader = csv.DictReader(stream)
        if tuple(reader.fieldnames or ()) != FIELDS:
            raise ValueError('unexpected CSV schema')
        for row in reader:
            q = row['quantity']
            if UNITS.get(q) != row['unit'] or q not in UNITS:
                raise ValueError('wrong quantity/unit')
            issue, target, available, released = (
                date.fromisoformat(row[k]) for k in FIELDS[2:6])
            if not available < issue < target <= released:
                raise ValueError('invalid chronology or potential leakage')
            key = q, issue, target
            if key in seen:
                raise ValueError('duplicate forecast case')
            seen.add(key)
            values = [float(row[k]) for k in FIELDS[6:9]]
            if not all(math.isfinite(v) for v in values):
                raise ValueError('nonfinite forecast or truth')
            pairs.append(Pair(q, (target-issue).days, *values))
    if not pairs:
        raise ValueError('empty evaluation input')
    return pairs


def score(pairs):
    """Paired MAE/RMSE and candidate-minus-baseline bias; no confidence claim."""
    groups = defaultdict(list)
    for pair in pairs:
        groups[pair.quantity, pair.horizon].append(pair)
    result = []
    for (quantity, horizon), group in sorted(groups.items()):
        n = len(group)
        baseline = [p.baseline-p.observed for p in group]
        candidate = [p.candidate-p.observed for p in group]
        bmae = math.fsum(map(abs, baseline))/n
        cmae = math.fsum(map(abs, candidate))/n
        brmse = math.sqrt(math.fsum(e*e for e in baseline)/n)
        crmse = math.sqrt(math.fsum(e*e for e in candidate)/n)
        result.append((quantity, UNITS[quantity], horizon, n, bmae, cmae,
                       brmse, crmse, math.fsum(baseline)/n,
                       math.fsum(candidate)/n,
                       None if bmae == 0 else 1-cmae/bmae))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('paired_csv')
    args = parser.parse_args()
    writer = csv.writer(__import__('sys').stdout, lineterminator='\n')
    writer.writerow(('quantity','unit','horizon_days','n','baseline_mae',
                     'candidate_mae','baseline_rmse','candidate_rmse',
                     'baseline_bias','candidate_bias','mae_skill'))
    for row in score(read_pairs(args.paired_csv)):
        writer.writerow([format(x,'.9g') if isinstance(x,float) else
                         'undefined' if x is None else x for x in row])


if __name__ == '__main__':
    main()
