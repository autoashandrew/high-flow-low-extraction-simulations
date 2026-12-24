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

**Start with `index.html`** — an interactive summary of the results: a live
two-lever explorer (flow maldistribution σ × diffusion recovery), the ranked
medication panel, and the tissue-oxygen maps. Open it in any browser.

**Everything here is scenario pricing, not prediction.** These models price what a
stated biological effect *would be worth* if it occurred. None of them establishes
that any drug produces that effect in this patient. Anchor quality is stated next
to every number, and the distinction is the point of the exercise.

## Layout

- `index.html` — interactive results page (D3; engine is the calibrated model below)
- `prototype/` — the 3-layer pattern-pricing model (code)
- `panel/` — the medication-panel pricing code
- `models/` — external-model survey (`open-source-model-sweep.md`), network
  configurations and run inputs for CASCADE and AngioABM
- `results/` — all outputs: `REPORT.md` (prototype), `PANEL.md` (panel, both
  modelling frames side by side), the result JSONs, `figs/`, and one folder per
  external model with its full run log and data files

## Headline findings

**Pattern beats count.** In the prototype, +30% capillary growth is worth
**+15.0%** peak VO₂ if the new vessels spread evenly, **−18.5%** if they cluster
into short wide fast paths. At +30% surface, σ ≥ ~1.4 erases the entire surface
gain. CASCADE's vessel-resolved solver shows the same geography effect in tissue
oxygen: clustered growth leaves far-side tissue at 0.002 vs 0.073 normalised O₂
while the *mean* barely changes.

**The panel** (15 scenarios; full table in `results/PANEL.md`): glycocalyx-leg
scenarios price highest (sulodexide grid +7.6% to +39.1%), the statin row
(+19.0%) is the only one anchored to a human measurement of its mechanism
(Meuwese 2009), and the angiogenic-pattern scenarios span the widest range of
any family — +15.0% to −18.5% depending entirely on growth pattern. Known frame
caveat: this CTH frame prices σ-correction ~3× higher than Twin v3 did; Twin
numbers are shown alongside.

**Receptor abundance ≠ signalling.** In AngioABM — the one model where VEGFR2 is
an explicit variable — raising VEGFR2 abundance 50% changed activated VEGFR2 not
at all: the shipped configuration is VEGF-limited, not receptor-limited.

## External models

| Model | Status | Run log |
|---|---|---|
| CASCADE (Stanford, vessel-resolved O₂) | ✅ ran | `results/cascade/` |
| Microvessel Chaste (angiogenesis, Docker) | ✅ ran | `results/chaste/` |
| AngioABM (Kühn & Checa VEGFR2/Dll4-Notch) | ✅ ran | `results/angioabm/` |
| rbc-oxy 0.3.0 · WoundSim · Chen & Popel eNOS CellML | ✅ ran | `results/small-models/` |
| numPTI (virtual mouse) | ❌ blocked — Qt/GUI-only, no loadable network input ships | `results/numpti/` |
| PK-Sim / MoBi | ❌ blocked — no .NET/R route on the build machines | `results/pksim/` |

Notable run-log entry: AngioABM's shipped example segfaults because the
VEGFR1-branch code requires a `svegfr1bound` local variable its own example.xml
omits (diagnosed under AddressSanitizer; fix applied to run copies only).

## Reproducing
- Prototype & panel: `python3 prototype/prototype.py`, `python3 panel/panel.py` (numpy only).
- CASCADE: carlkohnke/CASCADE, CPU publication lockfile; configs in `models/cascade/`.
- AngioABM: ModularABM/AngioABM (GitLab, branch VEGFR1) + Boost 1.83; run XMLs in `models/angioabm/`.
- Chaste: `docker pull jmsgrogan/microvessel-chaste`; headless conversion of the
  off-lattice literate-paper tutorial; geometry dumps in `results/chaste/`.
- Small models: rbc-oxy 0.3.0 (PyPI), WoundSim 0.1.0 (PyPI), Chen & Popel CellML
  via Myokit + SciPy — commands in `results/small-models/RUN.md`.

## Licence
No licence file yet — the author's call, as with the companion repos.
