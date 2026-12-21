"""Explicit SI-unit first-order models; no observational data are fetched."""
from __future__ import annotations

import argparse
import csv
import math
from dataclasses import dataclass
from pathlib import Path

C = 299_792_458  # m/s, exact BIPM
R = 6_371_000  # m, approximate mean radius
AREA = 4 * math.pi * R**2
YEAR = 365.25 * 24 * 3600  # Julian year, seconds


def finite(name: str, value: float, nonnegative: bool = False) -> float:
    if not math.isfinite(value) or (nonnegative and value < 0):
        raise ValueError(f"{name} must be finite" + (" and nonnegative" if nonnegative else ""))
    return value


def fraction(name: str, value: float) -> float:
    finite(name, value, True)
    if value > 1:
        raise ValueError(f"{name} must be in [0, 1]")
    return value


def equivalent_mass_kg(energy_j: float) -> float:
    return finite("energy_j", energy_j) / C**2


def retained_mass_kg(power_w: float, seconds: float) -> float:
    return equivalent_mass_kg(finite("power_w", power_w) * finite("seconds", seconds, True))


def global_flux_power_w(flux_w_m2: float) -> float:
    return finite("flux_w_m2", flux_w_m2) * AREA


def planetary_radiative_power_w(incoming_w_m2: float, planetary_albedo: float,
                                outgoing_lw_w_m2: float) -> float:
    """Net positive inward, for TOA global means, excluding other radiation."""
    incoming = finite("incoming_w_m2", incoming_w_m2, True)
    reflected = incoming * fraction("planetary_albedo", planetary_albedo)
    outgoing = finite("outgoing_lw_w_m2", outgoing_lw_w_m2, True)
    return global_flux_power_w(math.fsum([incoming, -reflected, -outgoing]))


@dataclass(frozen=True)
class BoundaryLedger:
    """Signed/minimal open-system first-order ledger. All powers in watts.

    In/out EM and matter rest-mass rates are nonnegative magnitudes.
    Material excess power, other radiation and external work are signed net inward.
    Callers must avoid overlap; no validation can detect duplicated physical data.
    """
    em_in_w: float = 0.0
    em_out_w: float = 0.0
    material_in_kg_s: float = 0.0
    material_out_kg_s: float = 0.0
    material_excess_net_w: float = 0.0
    other_radiation_net_w: float = 0.0
    external_work_net_w: float = 0.0

    def net_power_w(self) -> float:
        return math.fsum([
            finite("em_in_w", self.em_in_w, True),
            -finite("em_out_w", self.em_out_w, True),
            finite("material_excess_net_w", self.material_excess_net_w),
            finite("other_radiation_net_w", self.other_radiation_net_w),
            finite("external_work_net_w", self.external_work_net_w),
        ])

    def mass_change_kg(self, seconds: float) -> float:
        net_material = (
            finite("material_in_kg_s", self.material_in_kg_s, True)
            - finite("material_out_kg_s", self.material_out_kg_s, True)
        )
        return math.fsum([retained_mass_kg(self.net_power_w(), seconds),
                          net_material * finite("seconds", seconds, True)])


def site_albedo_power_w(site_area_m2: float, irradiance_w_m2: float,
                        baseline_albedo: float, new_albedo: float,
                        escape_factor: float) -> float:
    """Direct initial shortwave perturbation; excludes climate feedback."""
    return (
        finite("site_area_m2", site_area_m2, True)
        * finite("irradiance_w_m2", irradiance_w_m2, True)
        * (fraction("baseline_albedo", baseline_albedo) - fraction("new_albedo", new_albedo))
        * fraction("escape_factor", escape_factor)
    )


def one_box_mass_kg(forcing_w_m2: float, heat_capacity_j_m2_k: float,
                    restoring_w_m2_k: float, seconds: float) -> float:
    """Climate-inventory mass-equivalent difference relative to a baseline;
    constant forcing, zero initial anomaly, no other perturbations.
    """
    f = finite("forcing_w_m2", forcing_w_m2)
    cap = finite("heat_capacity_j_m2_k", heat_capacity_j_m2_k, True)
    lam = finite("restoring_w_m2_k", restoring_w_m2_k, True)
    t = finite("seconds", seconds, True)
    if cap == 0:
        raise ValueError("heat capacity must be positive")
    if lam == 0:
        return retained_mass_kg(global_flux_power_w(f), t)
    # expm1 reduces cancellation at small t. Evaluate (1-exp(-x))/x
    # to avoid division by a very small restoring parameter.
    x = lam * (t / cap)
    ratio = -math.expm1(-x) / x if x else 1.0
    return equivalent_mass_kg(AREA * f * t * ratio)


def evaluate(row: dict[str, str]) -> float:
    def get(key: str) -> float:
        value = row.get(key, "")
        if value == "":
            raise ValueError(f"{row.get('id', '?')}: missing {key}")
        return float(value)
    kind = row["kind"]
    if kind == "inventory_flux":
        return retained_mass_kg(global_flux_power_w(get("flux_w_m2")), get("years") * YEAR)
    if kind == "retained_power":
        return retained_mass_kg(get("power_w"), get("years") * YEAR)
    if kind == "stored_energy":
        return equivalent_mass_kg(get("energy_j"))
    if kind == "albedo_upper_assumption":
        power = site_albedo_power_w(get("site_area_m2"), get("irradiance_w_m2"),
                                    get("baseline_albedo"), get("new_albedo"), get("escape_factor"))
        return retained_mass_kg(power, get("years") * YEAR)
    if kind == "one_box":
        return one_box_mass_kg(get("flux_w_m2"), get("heat_capacity_j_m2_k"),
                               get("restoring_w_m2_k"), get("years") * YEAR)
    if kind == "boundary":
        ledger = BoundaryLedger(**{name: get(name) for name in BoundaryLedger.__dataclass_fields__})
        return ledger.mass_change_kg(get("years") * YEAR)
    raise ValueError(f"Unknown kind: {kind}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scenarios", type=Path)
    args = parser.parse_args()
    with args.scenarios.open(encoding="utf-8", newline="") as stream:
        writer = csv.writer(__import__("sys").stdout, lineterminator="\n")
        writer.writerow(["id", "kind", "scope", "evidence_type", "mass_equivalent_kg", "mass_equivalent_tonnes"])
        for row in csv.DictReader(stream):
            mass = evaluate(row)
            writer.writerow([row["id"], row["kind"], row["scope"], row["evidence_type"],
                             f"{mass:.10g}", f"{mass / 1000:.10g}"])


if __name__ == "__main__":
    main()
