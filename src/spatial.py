"""First-order rigid-Earth sensitivity model; not a geodetic inversion."""
import math

C = 299_792_458
M = 5.97e24
R = 6.371e6
I_Z = 0.3307 * M * R**2
T = 86400.0  # representative mean solar day, not precise sidereal rotation period


def energy_mass(joules):
    return joules / C**2


def position(latitude_deg, longitude_deg, radius=R):
    if not -90 <= latitude_deg <= 90 or radius < 0:
        raise ValueError('invalid latitude or radius')
    lat, lon = map(math.radians, (latitude_deg, longitude_deg))
    return (radius * math.cos(lat) * math.cos(lon),
            radius * math.cos(lat) * math.sin(lon), radius * math.sin(lat))


def moments(cells):
    """Cells: signed kg, Cartesian metres; expressed in original Earth-fixed frame.

    Return net mass, barycentre shift (linearized), full inertia perturbation,
    and solar-day sensitivity under fixed axial angular momentum/no coupling.
    """
    cells = list(cells)
    net = math.fsum(m for m, r in cells)
    shift = tuple(math.fsum(m * r[i] for m, r in cells) / M for i in range(3))
    inertia = tuple(tuple(math.fsum(m * ((math.fsum(rk*rk for rk in r) if i == j else 0.0) - r[i]*r[j]) for m, r in cells) for j in range(3)) for i in range(3))
    return net, shift, inertia, T * inertia[2][2] / I_Z


def examples():
    pole = position(90, 0)
    eq = position(0, 0)
    opposite = position(0, 180)
    m = energy_mass(1e15)
    yield '1 PJ retained at equator', [(m, eq)]
    yield '1 PJ retained at pole', [(m, pole)]
    yield '1 PJ split across opposite equatorial sites', [(m/2, eq), (m/2, opposite)]
    yield '1 PJ energy transferred pole to equator', [(-m, pole), (m, eq)]
    yield '1 Gt material transferred pole to equator', [(-1e12, pole), (1e12, eq)]


if __name__ == '__main__':
    print('case,net_kg,centre_shift_m,delta_Izz_kg_m2,delta_day_s')
    for name, cells in examples():
        net, shift, inertia, day = moments(cells)
        print(f'{name},{net:.8e},{math.hypot(*shift):.8e},{inertia[2][2]:.8e},{day:.8e}')
