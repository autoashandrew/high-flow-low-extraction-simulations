# 3-Layer Prototype: Capillary Growth Pattern → Extraction → Whole-Body VO2
**Built and run Dec 24, 2026, locally (a local workstation unreachable). Prototype v0.1 — pattern pricing, NOT a BPC-157 efficacy model.**

## Question
If an angiogenic agent (BPC-157 is the candidate that prompted this) grew +30% more
capillaries in Patient 1's muscle, would extraction rise? Answer depends on the
*pattern* of growth, not the amount.

## How the layers connect (sigma is measured, not assumed)
- **Layer 1 — network generation:** 100 parallel capillaries in a tissue slab,
  lengths/radii jittered (lognormal). Flow per capillary by Poiseuille (Q ∝ r⁴/L);
  transit time t = volume/Q. EVEN growth: +30 capillaries placed by farthest-point
  sampling, median length/radius. UNEVEN growth: +30 capillaries clustered at 3
  hotspots, short (×0.45) and wide (×1.25) — immature fast paths.
- **Layer 2 — CTH extraction:** flow-weighted σ/MTT is *measured* from each generated
  network, then extraction from the gamma-CTH formula 1−E = (1+kθ)^−α.
  k scales with total capillary surface (r·L summed) in both growth arms equally —
  the ONLY difference between arms is the σ the network generates.
- **Layer 3 — Fick:** peak VO2 at fixed peak CO 29.38 L/min; flow cost = CO needed
  for VO2 2,000 mL/min. 20 replicate networks per arm, medians + IQR.

## Calibration check
Generated baseline σ/MTT = 1.16 (prior fitted value 1.10 ✓). k calibrated so baseline
E = 0.542 exactly at median σ; replicate baseline median E = 0.533, VO2 −1.6% vs the
3,150 mL/min anchor (within replicate spread ✓). Implied patient k is 0.63× the k a
healthy network (σ 0.39, E 0.85) requires — consistent with the prior DMO2 ≈55–63%
finding, emerging here from calibration rather than being put in by hand.

## Results (medians, 20 replicates)
| Condition | σ/MTT | Surface | Extraction E | Peak VO2 | Flow cost @2,000 |
|---|---|---|---|---|---|
| Baseline | 1.16 [1.06–1.34] | ×1.00 | 0.533 [0.50–0.58] | 3,100 (−1.6%*) | 18.96 L/min |
| **Even +30%** | 1.03 [0.95–1.19] | ×1.28 | **0.623 [0.58–0.66]** | **3,621 (+15.0%)** | **16.23 (−13.0%)** |
| **Uneven +30%** | 1.72 [1.56–1.87] | ×1.16 | **0.442 [0.42–0.47]** | **2,566 (−18.5%)** | **22.90 (+22.8%)** |

*vs the 3,150 anchor; replicate noise, see calibration check.

## Headline
**Same intervention class, opposite signs: +15% vs −18.5% peak VO2 — a 33-point
spread driven entirely by growth pattern.** Uneven growth loses *despite* +16% more
exchange surface: the short, wide clustered vessels take a disproportionate flow
share (flow steal — see networks.png, bubble = flow share), transit times in them
are too short for oxygen to unload, and blood reaching well-perfused tissue falls.
This is the malignant-CTTH mechanism, now produced by a generated network rather
than asserted as a scenario. The σ-sweep (sigma_sweep.png) shows the general law:
at +30% surface, moving σ from 1.16 → 1.5 erases the entire surface gain
(E 0.599 → 0.512, below the no-growth baseline at σ ≥ ~1.4).

## What this does and does not establish
- DOES: prices the pattern risk of *any* angiogenesis-first intervention in this
  phenotype; identifies the deciding unknown (growth pattern / σ direction) and
  the deciding measurement (NIRS trace + eventually repeat extraction — a growth
  agent that raised density but worsened σ would show as a *worse* low-and-flat trace).
- DOES NOT: model BPC-157 itself. No dose, no VEGFR2-rate constant, no PBPK —
  none exists for non-injured muscle in any species. BPC-157 enters only as the
  motivation for the +30% growth arms; the same table applies to training-induced
  capillarisation, VEGF therapy, or any other angiogenic route.
- Limitations: 2-D parallel-capillary toy bed (no branching network, no myoglobin
  facilitation, no RBC spacing effects — rbc-oxy territory); uneven-arm geometry
  (×0.45 length, ×1.25 radius, 3 hotspots) is a chosen caricature of clustered
  sprouting, not a measured BPC-157 growth pattern; gamma-CTH kernel as in prior work.

## Files
prototype.py (model), plots.py, results.json, networks.png, sigma_sweep.png.
Open-source model sweep (external alternatives for each layer) pending — separate report.
