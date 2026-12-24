"""
3-layer prototype: capillary growth pattern -> extraction -> whole-body VO2
Patient: Ash / Patient 1 — high-flow, low-extraction
Baseline calibration (from prior validated work, Dec 1-10):
  peak extraction 0.542 (twin) / 0.55 (iCPET), peak VO2 3150 mL/min,
  peak cardiac output 29.38 L/min, CTH sigma/MTT ~1.10 patient, ~0.39 healthy,
  DMO2 ~55% of needed (diffusion/permeability deficit baked into k_patient)

Layer 1: synthetic capillary network generation (spatial, in a 100x100 tissue slab)
  - baseline: N=100 parallel capillaries, lengths/radii jittered, flows by Poiseuille (Q ~ r^4/L)
  - EVEN growth: +30 capillaries placed by farthest-point (maximise min distance to existing),
                 lengths/radii like baseline median -> they take an even flow share
  - UNEVEN growth: +30 capillaries clustered at 3 hotspots, short + wide (fast paths)
                 -> they take a disproportionate flow share (flow steal)
  Transit time per capillary t = volume / Q  (volume ~ r^2 * L), normalised to mean=1 (MTT)
  sigma/MTT is MEASURED from the generated network, not assumed.

Layer 2: CTH oxygen extraction (Jespersen & Ostergaard gamma-CTH, analytic)
  Transit times ~ Gamma(alpha, theta), alpha=(MTT/sigma)^2, theta=sigma^2/MTT
  Single-capillary kernel exp(-k*t);  1-E = (1 + k*theta)^-alpha
  k = effective permeability-surface / flow constant.
  k_patient calibrated so baseline network sigma gives E=0.542 exactly.
  Growth changes k in proportion to total capillary surface area (r*L summed),
  because more capillary wall = more exchange surface, in BOTH growth patterns equally.
  The ONLY difference between even and uneven is the sigma the network generates.

Layer 3: whole body (Fick)
  At fixed peak cardiac output (29.38 L/min, CaO2 from VO2/E/CO baseline):
     VO2 = CO * CaO2 * E   -> VO2 scales with E
  Flow cost at fixed submax VO2 (2000 mL/min): CO_needed = VO2 / (CaO2 * E)

Replicates: 20 seeds per condition, report median + IQR.
This is a pattern-pricing prototype. It does NOT model BPC-157 pharmacology:
no dose, no receptor data in non-injured muscle exists to model. It prices
the two growth PATTERNS any angiogenic agent could produce.
"""
import numpy as np, json

rng_master = np.random.default_rng(20261224)

# ---------- Layer 1: network generation ----------
def baseline_network(rng):
    n = 100
    # positions: rough grid + jitter (a real muscle bed is fairly regular)
    side = 10
    xs, ys = np.meshgrid(np.linspace(5, 95, side), np.linspace(5, 95, side))
    x = xs.ravel() + rng.normal(0, 2.5, n)
    y = ys.ravel() + rng.normal(0, 2.5, n)
    L = rng.lognormal(mean=np.log(100.0), sigma=0.42, size=n)   # length, arb units
    r = rng.lognormal(mean=np.log(1.0), sigma=0.20, size=n)     # radius
    return x, y, L, r

def add_even(x, y, L, r, rng, n_add=30):
    cand = rng.uniform(0, 100, size=(400, 2))
    pts = np.column_stack([x, y])
    chosen = []
    for _ in range(n_add):
        d = np.min(np.linalg.norm(cand[:, None, :] - pts[None, :, :], axis=2), axis=1)
        i = int(np.argmax(d))
        chosen.append(cand[i]); pts = np.vstack([pts, cand[i]])
    cx = np.array([c[0] for c in chosen]); cy = np.array([c[1] for c in chosen])
    L2 = rng.lognormal(mean=np.log(np.median(L)), sigma=0.20, size=n_add)
    r2 = rng.lognormal(mean=np.log(np.median(r)), sigma=0.10, size=n_add)
    return (np.concatenate([x, cx]), np.concatenate([y, cy]),
            np.concatenate([L, L2]), np.concatenate([r, r2]))

def add_uneven(x, y, L, r, rng, n_add=30):
    hotspots = rng.uniform(15, 85, size=(3, 2))
    cx, cy = [], []
    for i in range(n_add):
        h = hotspots[i % 3]
        cx.append(h[0] + rng.normal(0, 3.0)); cy.append(h[1] + rng.normal(0, 3.0))
    # clustered sprouts are short, wide, immature fast paths
    L2 = rng.lognormal(mean=np.log(np.median(L) * 0.45), sigma=0.30, size=n_add)
    r2 = rng.lognormal(mean=np.log(np.median(r) * 1.25), sigma=0.15, size=n_add)
    return (np.concatenate([x, np.array(cx)]), np.concatenate([y, np.array(cy)]),
            np.concatenate([L, np.array(L2)]), np.concatenate([r, np.array(r2)]))

def network_stats(L, r):
    Q = r**4 / L                      # Poiseuille flow per capillary
    Q = Q / Q.sum()                   # flow shares (total flow fixed)
    vol = r**2 * L
    t = vol / Q                       # transit time per capillary
    t = t / np.average(t, weights=Q)  # normalise flow-weighted mean transit = MTT = 1
    # flow-weighted sigma of transit times (what blood actually experiences)
    m = np.average(t, weights=Q)
    sigma = np.sqrt(np.average((t - m)**2, weights=Q))
    surface = np.sum(r * L)           # exchange surface proxy
    return sigma, surface, t, Q

# ---------- Layer 2: CTH extraction ----------
def extraction(sigma_ratio, k):
    if sigma_ratio < 1e-6:
        return 1 - np.exp(-k)
    alpha = 1.0 / sigma_ratio**2
    theta = sigma_ratio**2
    return 1 - (1 + k * theta) ** (-alpha)

def calibrate_k(sigma_ratio, target_E):
    lo, hi = 0.01, 50.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if extraction(sigma_ratio, mid) < target_E: lo = mid
        else: hi = mid
    return (lo + hi) / 2

# ---------- Run replicates ----------
BASE_E, BASE_VO2, BASE_CO = 0.542, 3150.0, 29.38   # L/min
CaO2 = BASE_VO2 / BASE_E / BASE_CO / 1000 * 1000   # mL O2 per L blood (consistent units below)
# VO2 (mL/min) = CO(L/min) * content(mL/L) * E ; content = VO2/(CO*E)
content = BASE_VO2 / (BASE_CO * BASE_E)            # ~197.8 mL/L, physiologic

results = {}
example = {}
for cond in ["baseline", "even", "uneven"]:
    Es, sigs, surfs = [], [], []
    for seed in range(20):
        rng = np.random.default_rng(1000 + seed)
        x, y, L, r = baseline_network(rng)
        if cond == "even":   x, y, L, r = add_even(x, y, L, r, rng)
        if cond == "uneven": x, y, L, r = add_uneven(x, y, L, r, rng)
        sigma, surface, t, Q = network_stats(L, r)
        Es.append((sigma, surface)); sigs.append(sigma); surfs.append(surface)
        if seed == 0: example[cond] = (x, y, L, r, Q)
    results[cond] = dict(sigma=np.array(sigs), surface=np.array(surfs), raw=Es)

base_sigma = float(np.median(results["baseline"]["sigma"]))
base_surface = float(np.median(results["baseline"]["surface"]))
k_patient = calibrate_k(base_sigma, BASE_E)
# healthy cross-check: same formalism, sigma 0.39, what k gives E=0.85?
k_healthy = calibrate_k(0.39, 0.85)

out = {"calibration": dict(baseline_sigma_over_MTT=round(base_sigma, 3),
                           target_sigma_patient_prior=1.10,
                           k_patient=round(float(k_patient), 3),
                           k_healthy_for_E085_at_sigma039=round(float(k_healthy), 3),
                           implied_k_ratio_patient_over_healthy=round(float(k_patient/k_healthy), 3),
                           CaO2_content_mL_per_L=round(float(content), 1),
                           baseline_E=BASE_E, baseline_VO2=BASE_VO2, baseline_CO_Lmin=BASE_CO),
       "conditions": {}}
for cond in ["baseline", "even", "uneven"]:
    sig = results[cond]["sigma"]; surf = results[cond]["surface"]
    k_vals = k_patient * (surf / base_surface)     # surface scales k, per-replicate
    E_vals = np.array([extraction(s, k) for s, k in zip(sig, k_vals)])
    VO2_vals = BASE_CO * content * E_vals
    flowcost_vals = 2000.0 / (content * E_vals)    # L/min needed for VO2=2000
    base_flowcost = 2000.0 / (content * BASE_E)
    out["conditions"][cond] = dict(
        sigma_median=round(float(np.median(sig)), 3),
        sigma_IQR=[round(float(np.percentile(sig, 25)), 3), round(float(np.percentile(sig, 75)), 3)],
        surface_ratio_median=round(float(np.median(surf / base_surface)), 3),
        E_median=round(float(np.median(E_vals)), 3),
        E_IQR=[round(float(np.percentile(E_vals, 25)), 3), round(float(np.percentile(E_vals, 75)), 3)],
        peak_VO2_median=round(float(np.median(VO2_vals))),
        peak_VO2_pct_vs_baseline=round(float(np.median(VO2_vals) / BASE_VO2 * 100 - 100), 1),
        flow_cost_2000_median_Lmin=round(float(np.median(flowcost_vals)), 2),
        flow_cost_pct_vs_baseline=round(float(np.median(flowcost_vals) / base_flowcost * 100 - 100), 1))
    print(cond, out["conditions"][cond])

# pure-sigma sweep at fixed k (pattern effect isolated from surface effect)
sweep = []
for sr in [0.39, 0.6, 0.8, 1.0, base_sigma, 1.3, 1.5, 1.8]:
    sweep.append(dict(sigma_ratio=round(sr, 2), E_at_patient_k=round(float(extraction(sr, k_patient)), 3),
                      E_at_patient_k_x130_surface=round(float(extraction(sr, k_patient*1.30)), 3)))
out["sigma_sweep"] = sweep
print(json.dumps(out["calibration"], indent=1)); print(sweep)

with open("/home/hatch/workspace/bpc157-prototype/results.json", "w") as f:
    json.dump(out, f, indent=1)
np.savez("/home/hatch/workspace/bpc157-prototype/example_networks.npz",
         **{f"{c}_x": example[c][0] for c in example},
         **{f"{c}_y": example[c][1] for c in example},
         **{f"{c}_Q": example[c][4] for c in example})
print("saved")
