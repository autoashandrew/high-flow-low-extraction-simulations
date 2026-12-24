"""Medication panel pricing in the prototype (sigma, k) frame.
Same Layer 2/3 machinery and calibration as prototype.py:
  sigma_patient (generated baseline) = 1.155, k_patient calibrated to E=0.542,
  k_healthy = 2.199 (E=0.85 at sigma 0.39). 'd-gap closed by X%' moves k
  X% of the way from k_patient toward k_healthy.
Drug -> parameter mappings are the Dec 1, 2026 league table's stated
modelling judgements (NOT measurements); anchor quality is reported per row.
"""
import numpy as np, json

def extraction(sigma_ratio, k):
    if sigma_ratio < 1e-6: return 1 - np.exp(-k)
    alpha = 1.0 / sigma_ratio**2; theta = sigma_ratio**2
    return 1 - (1 + k * theta) ** (-alpha)

def calibrate_k(sigma_ratio, target_E):
    lo, hi = 0.01, 50.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if extraction(sigma_ratio, mid) < target_E: lo = mid
        else: hi = mid
    return (lo + hi) / 2

SIG, E0, VO2_0, CO = 1.155, 0.542, 3150.0, 29.38
content = VO2_0 / (CO * E0)
k_pat = calibrate_k(SIG, E0)
k_health = calibrate_k(0.39, 0.85)
print(f"calibration: k_patient={k_pat:.3f} k_healthy={k_health:.3f} content={content:.1f} mL/L")

def price(name, sigma_mult=1.0, d_close=0.0, anchor=""):
    s = SIG * sigma_mult
    k = k_pat + d_close * (k_health - k_pat)
    E = extraction(s, k)
    vo2 = CO * content * E
    fc = 2000.0 / (content * E); fc0 = 2000.0 / (content * E0)
    row = dict(drug=name, sigma=round(s, 3), E=round(float(E), 3),
               peak_VO2=int(round(vo2)), VO2_pct=round(vo2 / VO2_0 * 100 - 100, 1),
               flow_cost_Lmin=round(float(fc), 2), flow_cost_pct=round(fc / fc0 * 100 - 100, 1),
               anchor=anchor)
    print(f"{name:38s} sigma={s:.3f} E={E:.3f} VO2={vo2:6.0f} ({row['VO2_pct']:+.1f}%) flowcost {fc:.2f} ({row['flow_cost_pct']:+.1f}%)")
    return row

rows = []
rows.append(price("BASELINE (no drug)", 1.0, 0.0, "measured"))
# --- glycocalyx / diffusion leg (Dec 1 sulodexide combo grid) ---
rows.append(price("Sulodexide - small (s x0.90, d 10%)", 0.90, 0.10, "judgement grid; human glycocalyx data exist for class"))
rows.append(price("Sulodexide - moderate (s x0.75, d 25%)", 0.75, 0.25, "judgement grid (Dec 1 primary scenario)"))
rows.append(price("Sulodexide - large (s x0.50, d 50%)", 0.50, 0.50, "judgement grid, upper end"))
rows.append(price("Endocalyx Pro - as sulodexide-small", 0.90, 0.10, "UNANCHORED: no human recovery data; ceiling = sulodexide"))
rows.append(price("Endocalyx Pro - half sulodexide-moderate", 0.87, 0.12, "UNANCHORED scenario"))
rows.append(price("Statin (s x0.78, d 30%)", 0.78, 0.30, "ANCHORED: Meuwese 2009 glycocalyx ~33% of deficit recovered"))
# --- rheology / patency leg (sigma only) ---
rows.append(price("Pentoxifylline (s x0.78, d 12%)", 0.78, 0.12, "Dec 1 league mapping; PAD tissue-O2 signal only"))
rows.append(price("Aspirin+heparin - modest (s x0.90)", 0.90, 0.0, "UNANCHORED: patency->sigma judgement, new in this panel"))
rows.append(price("Aspirin+heparin - strong (s x0.80)", 0.80, 0.0, "UNANCHORED scenario"))
rows.append(price("Midodrine (s x0.88, sigma leg only)", 0.88, 0.0, "Dec 1 mapping; preload leg NOT in this frame (understated)"))
# --- NO leg (two-sided, per Dec 1) ---
rows.append(price("Tadalafil - benefit sign (d 15%)", 1.0, 0.15, "No human anchor in phenotype; modelled both ways Dec 1"))
rows.append(price("Tadalafil - harm sign (s x1.15)", 1.15, 0.0, "Malignant-CTH sensitivity"))
# --- BPC-157 context rows (from prototype.py network runs, not this formula) ---
rows.append(dict(drug="BPC-157 - even growth +30% (prototype net)", sigma=None, E=0.623, peak_VO2=3621,
                 VO2_pct=15.0, flow_cost_Lmin=16.23, flow_cost_pct=-13.0, anchor="pattern scenario, no drug data"))
rows.append(dict(drug="BPC-157 - uneven growth +30% (prototype net)", sigma=None, E=0.442, peak_VO2=2566,
                 VO2_pct=-18.5, flow_cost_Lmin=22.90, flow_cost_pct=22.8, anchor="pattern scenario, no drug data"))
rows.append(dict(drug="BPC-157 - null in quiescent tissue", sigma=None, E=0.542, peak_VO2=3150,
                 VO2_pct=0.0, flow_cost_Lmin=18.96, flow_cost_pct=0.0, anchor="Brcic 2009 context-dependence"))

ranked = sorted([r for r in rows if r["drug"] != "BASELINE (no drug)"], key=lambda r: -r["VO2_pct"])
print("\nRANKED by peak VO2 %:")
for i, r in enumerate(ranked, 1): print(f"{i:2d}. {r['drug']:38s} {r['VO2_pct']:+.1f}%  E={r['E']}")
json.dump(dict(calibration=dict(k_patient=round(float(k_pat), 3), k_healthy=round(float(k_health), 3), sigma_patient=SIG),
               rows=rows, ranked=[r["drug"] for r in ranked]),
          open("/home/hatch/workspace/bpc157-prototype/panel_results.json", "w"), indent=1)
print("saved panel_results.json")
