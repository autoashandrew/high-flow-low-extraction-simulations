"""Build EVEN vs UNEVEN capillary-bed networks for CASCADE (custom CSV mode).
Domain: 1 cm cube, coords -0.5..0.5 (as CASCADE demo).
Both networks: a trunk along the bottom edge, risers, and laterals ending in
terminal outlets. Same segment count target, same radius grades, same total
inflow setting in the run configs. Difference is purely SPATIAL PATTERN:
  EVEN:   risers/laterals spread over the whole cube on a regular grid.
  UNEVEN: terminals clustered in the inlet third of the cube, plus 6 short,
          wide shunt segments right at the inlet; the far 2/3 of the cube
          gets only a sparse skeleton.
"""
import csv, itertools, numpy as np

def write_csv(path, segs):
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["start_x","start_y","start_z","end_x","end_y","end_z","radius_cm"])
        for s in segs: w.writerow([f"{v:.6f}" for v in s])
    print(path, len(segs), "segments")

R_TRUNK, R_RISER, R_LAT, R_TERM = 0.009, 0.0045, 0.0028, 0.0016

def comb_network(riser_xs, lateral_ys, z_levels, shunt_specs=None):
    """Trunk along x at y=-0.45,z=-0.45. Risers at each x go up y.
    At each (x, y) a lateral goes up z through z_levels, terminal at top."""
    segs = []
    # trunk, segmented at each riser x
    xs_sorted = sorted(riser_xs)
    prev = -0.45
    for x in xs_sorted:
        segs.append((prev, -0.45, -0.45, x, -0.45, -0.45, R_TRUNK)); prev = x
    segs.append((prev, -0.45, -0.45, 0.45, -0.45, -0.45, R_TRUNK))  # trunk end = terminal
    for x in riser_xs:
        ys_sorted = sorted(lateral_ys)
        prev = -0.45
        for y in ys_sorted:
            segs.append((x, prev, -0.45, x, y, -0.45, R_RISER)); prev = y
        for y in lateral_ys:
            prevz = -0.45
            for z in z_levels:
                segs.append((x, y, prevz, x, y, z, R_LAT if z < max(z_levels) else R_TERM))
                prevz = z
    if shunt_specs:
        for (dx, dy, dz, r) in shunt_specs:
            segs.append((-0.45, -0.45, -0.45, -0.45+dx, -0.45+dy, -0.45+dz, r))
    return segs

# EVEN: 6 risers x 5 laterals x 4 z-levels, spread across the whole cube
even = comb_network(
    riser_xs=[-0.36, -0.18, 0.0, 0.18, 0.36, 0.44],
    lateral_ys=[-0.36, -0.18, 0.0, 0.18, 0.36],
    z_levels=[-0.18, 0.09, 0.36, 0.45])
write_csv("/home/hatch/workspace/bpc157-prototype/external/cascade/exp/even.csv", even)

# UNEVEN: risers clustered near inlet (x <= 0.0), only 2 sparse risers beyond;
# z-levels compressed; plus 6 short wide shunts at the inlet.
uneven = comb_network(
    riser_xs=[-0.42, -0.33, -0.24, -0.15, -0.06, 0.03],
    lateral_ys=[-0.36, -0.18, 0.0, 0.18, 0.36],
    z_levels=[-0.18, 0.09, 0.36, 0.45],
    shunt_specs=[(0.06, 0.05, 0.05, 0.006), (0.05, 0.09, 0.03, 0.006),
                 (0.09, 0.03, 0.07, 0.006), (0.04, 0.06, 0.10, 0.006),
                 (0.10, 0.08, 0.02, 0.006), (0.03, 0.10, 0.06, 0.006)])
write_csv("/home/hatch/workspace/bpc157-prototype/external/cascade/exp/uneven.csv", uneven)
