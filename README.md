# High Flow, Low Extraction — Simulations

Simulation studies for a single, well-characterised patient profile ("Patient 1"):
**high-flow, low-extraction long COVID** — peak cardiac output ~150% of predicted
(29.4 L/min) and peak VO₂ 114% of predicted (3,150 mL/min), but peak oxygen
extraction of only ~0.55 against ~0.85 in healthy controls. Capillary transit-time
heterogeneity is the leading mechanistic candidate: fitted σ/MTT ≈ 1.10 vs ≈ 0.39
healthy, with the Dec 2026 rbc-oxy analysis attributing the abnormal shortfall to
flow heterogeneity rather than diffusion limitation.

Patient data (PII-swept, CC0): see the companion site repo
`autoashandrew/high-flow-low-extraction`.

**Everything here is scenario pricing, not prediction.** These models price what a
stated biological effect *would be worth* if it occurred. None of them establishes
that any drug produces that effect in this patient. Anchor quality is stated next
to every number, and the distinction is the point of the exercise.

## Contents

### `prototype/` — 3-layer pattern-pricing prototype
Synthetic capillary networks (Layer 1) → gamma-CTH extraction (Layer 2) →
whole-body Fick (Layer 3), calibrated to the patient (E = 0.542, k = 1.375).
Headline: +30% capillary growth is worth **+15.0%** peak VO₂ if the new vessels
spread evenly, **−18.5%** if they cluster into short wide fast paths. The pattern
spread is wider than most drugs' entire priced effect.

### `panel/` — medication panel, ranked
Fifteen scenarios priced in the prototype's (σ, k) frame using the Dec 1, 2026
league table's drug→parameter mappings: sulodexide, Endocalyx Pro, statin,
pentoxifylline, aspirin+heparin, midodrine, tadalafil (both signs), and the
BPC-157 pattern scenarios for scale. The statin row is the only one anchored to a
human measurement of its mechanism (Meuwese 2009). A known frame caveat applies:
this CTH frame prices σ-correction ~3× higher than Twin v3 did; Twin numbers are
shown alongside in `PANEL.md`.

### `models/` — external open-source models, run
A sweep of every credible open-source model touching any layer of the problem
(`open-source-model-sweep.md`), followed by actual runs. Each folder holds the
run log with verbatim outputs; nothing here is a summary of somebody else's demo.

| Model | Status | Headline result |
|---|---|---|
| CASCADE (Stanford, vessel-resolved O₂) | ✅ ran | +30% even density → +3.4% mean tissue O₂; clustered growth → far-half tissue O₂ 0.073 → 0.002 at near-unchanged average |
| Microvessel Chaste (shaman, Docker) | ✅ ran | Emergent VEGF-driven growth was spatially **even** (sprout-origin CV 0.04) under a broad ligand field — pattern risk is configuration-dependent |
| AngioABM (Kühn & Checa VEGFR2/Dll4-Notch) | ✅ ran | +50% VEGFR2 abundance → activated VEGFR2 **identical** (VEGF-limited, not receptor-limited); halving VEGFR2 degradation → +131% abundance, ~+2–4% signalling |
| rbc-oxy 0.3.0 | ✅ ran | Patient heterogeneity costs 17.8% extraction vs 2.7% healthy; gap is pure shunting |
| WoundSim | ✅ ran | Growth factor off: never heals (300 steps). On: healed in 48 steps |
| Chen & Popel 2006 eNOS (CellML) | ✅ ran | NO production inside the paper's predicted range, scaling with eNOS level |
| numPTI (virtual mouse) | ❌ blocked | Qt/GUI-only, no loadable network input ships |
| PK-Sim / MoBi | ❌ blocked | No .NET/R route on the build machine; BPC-157 has no measurable PK inputs in any case |

Notable run-log entries: CASCADE's install requires redirecting TMPDIR on
small-tmpfs VMs; AngioABM's shipped example segfaults because the VEGFR1-branch
code requires a `svegfr1bound` local variable its own example.xml omits
(diagnosed under AddressSanitizer; fix applied to run copies only, repo example
untouched — see `models/angioabm/RUN.md`).

### `figs/`
`cascade_maps.png` — CASCADE tissue-oxygen maps (even / clustered / diffusion-leg).
`panel_chart.png` — the ranked panel. `networks.png`, `sigma_sweep.png` — prototype.

## The BPC-157 question that started this
BPC-157 reportedly up-regulates VEGFR2 and promotes angiogenesis (Hsieh 2017, in
injured/ischaemic tissue). Priced against this profile: the angiogenic class's
value is dominated by growth *pattern*, which no current evidence controls; the
receptor up-regulation mechanism showed no signalling effect in the one model
where VEGFR2 is an explicit variable; and no study in any species has measured
extraction on BPC-157. Human evidence as of Dec 2026: 3 small published studies,
30 people, very low certainty (2026 systematic review).

## Reproducing
- Prototype & panel: `python3 prototype/prototype.py`, `python3 panel/panel.py` (numpy only).
- CASCADE: carlkohnke/CASCADE, CPU publication lockfile; configs in `models/cascade/`.
- AngioABM: ModularABM/AngioABM (GitLab, branch VEGFR1) + Boost 1.83; run XMLs in `models/angioabm/`.
- Chaste: `docker pull jmsgrogan/microvessel-chaste`; headless conversion of the
  off-lattice literate-paper tutorial; geometry dumps in `models/chaste/`.
- Small models: rbc-oxy 0.3.0 (PyPI), WoundSim 0.1.0 (PyPI), Chen & Popel CellML
  via Myokit + SciPy — commands in `models/small-models/RUN.md`.

## Licence
No licence file yet — the author's call, as with the companion repos.
