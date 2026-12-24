# Small verified models — run report
**Date:** 2026-12-24 · **Location:** `~/workspace/bpc157-prototype/external/small-models/` only
**Environment:** Linux VM, Python 3.12, one venv per model, no docker. All numbers below are verbatim program output (logs in `logs/`); nothing is estimated or reconstructed.
**Patient inputs used:** gamma-CTH σ/MTT ≈ 1.10 (patient) vs ≈ 0.39 (healthy), from the sweep report.

---

## 1. rbc-oxy 0.3.0 (PyPI, MIT) — ✅ RAN

**Install / commands**
```
cd rbc-oxy && python3 -m venv venv && ./venv/bin/pip install "rbc-oxy==0.3.0"
./venv/bin/python run_rbc_oxy.py        # script saved in rbc-oxy/
```
Exactly 0.3.0 installed (pip show: `Name: rbc-oxy / Version: 0.3.0`, requires numpy, scipy).

**Test suite:** the 0.3.0 wheel ships **no test files** — the installed distribution's file list (`importlib.metadata`) contains only the `rbc_oxy/` package modules, its Streamlit app, and dist-info; there is no `tests/` directory to run. Test-suite step therefore not applicable to the wheel as shipped (not a failure of the model code).

**Run:** `simulate_cth(mtt_s=0.75, cth_s=CV×0.75)` — all other arguments at package defaults (arterial PO₂ 100 mmHg, tissue PO₂ 20 mmHg, `mode="coupled"`, Dash ODC, P50 26.8). ⚠️ Read the OER values as *capillary-model OER under those default conditions*, **not** as the patient's peak iCPET extraction (0.542) — different quantity, different conditions.

| Output (CTHResult) | Patient CV 1.10 (cth 0.825 s) | Healthy CV 0.39 (cth 0.2925 s) |
|---|---|---|
| gamma_alpha | 0.8264462809917354 | 6.574621959237345 |
| **oer_effective** | **0.23533596158563672** | **0.2786349360818176** |
| oer_homogeneous (same MTT, no heterogeneity) | 0.2863700944216373 | 0.2863700944216373 |
| **extraction_penalty** | **0.051034132836000584** | **0.007735158339819692** |
| **relative_extraction_penalty_pct** | **17.821041313364386 %** | **2.7011054891893926 %** |
| pv_o2_mmhg (mixed-venous PO₂) | 41.5850430188874 | 38.77249417767906 |
| sv_o2 | 0.7518216775722417 | 0.7093205060130638 |
| ca_o2_ml_dl | 19.931013604568037 | 19.931013604568037 |
| cv_o2_ml_dl | 15.24052935256061 | 14.377536902813384 |
| o2_unloaded_ml_dl | 4.690484252007426 | 5.5534767017546525 |
| mean_capillary_so2 | 0.7327955776289155 | 0.800524782277354 |
| arterial_so2 | 0.9761698310730366 | 0.9761698310730366 |

Interpretation, in the model's own terms: at identical MTT and identical homogeneous OER (0.2864), raising transit-time heterogeneity from CV 0.39 → 1.10 costs 17.8% of extraction (vs 2.7%) and leaves venous blood *more* oxygenated (PvO₂ 41.6 vs 38.8 mmHg; O₂ unloaded 4.69 vs 5.55 mL/dL) — the functional-shunting signature, reproduced by the shipped code.

**NIRS forward model** — `predict_nirs_from_capillary(cth_result)`, all defaults:

| NIRSForwardResult | Patient CV 1.10 | Healthy CV 0.39 |
|---|---|---|
| **tsi_pct** | **84.15624751741844** | **83.08452849112588** |
| o2hb_um | 150.60015573943627 | 147.4325675073872 |
| hhb_um | 44.86990321185131 | 48.037491443900386 |
| thb_um | 195.4700589512876 | 195.4700589512876 |
| o2mb_um | 271.58910144915666 | 269.3801636005759 |
| hmb_um | 34.613941291987175 | 36.82287914056798 |
| so2_hb | 0.7704512729336559 | 0.7542462937719191 |
| so2_mb | 0.8869575527985563 | 0.8797435884015787 |
| hb_signal_fraction | 0.3896363155446342 | 0.3896363155446342 |
| po2_tissue_mmhg (echoes PvO₂) | 41.5850430188874 | 38.77249417767906 |

Note the counter-intuitive sign, worth flagging rather than smoothing over: under these default conditions the *patient-CV* run gives a slightly **higher** TSI% (84.16 vs 83.08), because the forward model defaults its tissue PO₂ to the run's mixed-venous PO₂, which is higher when less O₂ is unloaded. TSI here is not a standalone discriminator at these settings.

Full verbatim output: `logs/rbc-oxy-run.txt`.

---

## 2. WoundSim 0.1.0 (PyPI, MIT) — ✅ RAN

**Install / commands**
```
cd woundsim && python3 -m venv venv && ./venv/bin/pip install woundsim
./venv/bin/python run_woundsim.py       # script saved in woundsim/
```
pip show: `Name: woundsim / Version: 0.1.0 / License: MIT`, requires gymnasium, matplotlib, numpy, scipy.

**Environment used:** `woundsim/WoundIschemic-v0` (Xue–Friedman simplified ischemic-wound ODEs; state `[wound_area, oxygen, VEGF, macrophages, fibroblasts, ECM]`; action `[revascularization, growth_factor]` ∈ [0,1]²; dt = 2.0, max_steps = 300, healed ⇔ wound_area < 0.05; seed 42, difficulty default "moderate", initial state `[0.5, 30, 5, 0.2, 0.05, 0.02]`).
Two gotchas, both hit and documented: the env id is namespaced (`gym.make("WoundIschemic-v0")` raises `NameNotFound`), and calling `woundsim.register_envs()` a second time double-registers (warnings) — import alone registers.

**Results (constant action every step):**

| Arm | Steps | Healed? | Final wound_area | Final O₂ | Final VEGF | Final ECM | Total reward |
|---|---|---|---|---|---|---|---|
| **Baseline — action [0, 0]** (growth_factor 0) | 300 (truncated) | **No** | 0.49923005637404144 | 83.33846615818099 | 3.39804894e-78 | 3.16576712e-14 | −150.2001 |
| **Increased growth_factor — action [0, 1]** (the BPC-157-like input) | **48** | **Yes** | 0.04635366699121214 | 50.7355209431989 | 16.66666667 | 1.0 | 0.6865 |
| Extra (not requested, for context) — action [1, 1] revasc + growth | 47 | Yes | 0.04144368859457557 | 64.78514616183807 | 16.66666667 | 1.0 | −3.4183 |

In words: with no treatment the ischemic wound essentially never closes (0.500 → 0.499 in 300 steps, ECM collapses to ~0). Holding growth_factor at maximum closes it in 48 steps (= 96 simulated days at dt 2 d/step), with VEGF rising 5 → 16.67 and ECM reaching its 1.0 ceiling. Adding full revascularization on top buys only 1 step. Caveats unchanged from the sweep: this is a wound-closure proxy endpoint in an unvalidated 2026 re-implementation — it demonstrates the knob works as designed, not that BPC-157 closes wounds or raises extraction.

Full verbatim output: `logs/woundsim-run2.txt` (the first attempt's `NameNotFound` error is in `logs/woundsim-run.txt`).

---

## 3. Chen & Popel 2006 eNOS CellML model (Physiome Repository) — ✅ RAN (via a fallback route; primary routes blocked, documented below)

**Download — succeeded, openly available.**
Exposure page: https://models.cellml.org/exposure/978eebb4d528a260455736d969b85c88
Workspace archive (exact URL taken from the exposure page's HTML):
```
curl -sL "https://models.cellml.org/workspace/chen_popel_2006/@@archive/d11553916e057a09771ec42b191a56d5dab23a48/tgz" -o workspace.tgz
```
Archive contents: `chen_popel_2006.cellml`, `chen_popel_2006.session.xml`, `chen_2006.{png,svg,ai,xul}` — saved under `chen-popel/workspace/`. The PMR "generated OMEX" download was also tried; it contains only the same CellML file + manifest, no SBML/SED-ML.

**Simulation routes tried, in order:**
1. **Tellurium `loadCellMLModel` — BLOCKED.** Verbatim error:
   `NotImplementedError: CellML support was not compiled into Antimony, so conversion is not available.` (tellurium 2.2.13.1, antimony 3.3.0; also needed a manual `pip install six` before tellurium would import at all.)
2. **libCellML 0.7.2 Generator — BLOCKED.** The file is CellML 1.0/1.1; libCellML only handles CellML 2.0. Parser: "Given model is a CellML 1.0 model but strict parsing mode is on." Analyser: "Model '' does not have a valid name attribute…" and an analyser model of type 3 with 0 states — no code could be generated.
3. **cellmlmanip 0.3.8 — PARTIALLY RAN.** Initial load failed RelaxNG validation on the file's numeric MathML `id="0"`-style attributes; after stripping the `id` attribute from the 15 `<math>` elements of a *copy* (`chen-popel/chen_popel_2006_cleaned.cellml`, original untouched) it loaded: model `chen_2006`, 38 equations, 15 state variables. Its sympy number handling made direct lambdify awkward, so it was not used for the final integration.
4. **Myokit 1.41.0 — RAN.** The CellML importer parsed the *original* file cleanly (15 states, listed in the script). `myokit.Simulation` itself failed to compile — verbatim cause: `fatal error: sundials/sundials_config.h: No such file or directory` (SUNDIALS dev headers absent on this VM). Fallback that worked: use `model.evaluate_derivatives(state=…)` as the RHS and integrate with SciPy `solve_ivp` (LSODA, rtol 1e-9, atol 1e-12) — a full time course, run with:
   ```
   cd chen-popel && ./venv/bin/python run_chen_popel.py   # script saved in chen-popel/
   ```

**Time course (0–100 s; Arg initial 100 µM; the three Fe3 initial values are the three Figure-2 conditions named on the exposure page; NO has no sink in this model, so NO accumulates — the production *rate* dNO/dt is the comparable output):**

| Fe3 (eNOS) initial | NO @10 s | NO @50 s | NO @100 s | **dNO/dt @100 s** | Citrulline @100 s | NO3 @100 s |
|---|---|---|---|---|---|---|
| 0.045 µM | 0.159014 µM | 0.840166 µM | 1.692588 µM | **0.017059 µM/s** | 1.721481 µM | 0.028525 µM |
| 0.030 µM | 0.106005 µM | 0.559993 µM | 1.127916 µM | **0.011363 µM/s** | 1.147170 µM | 0.019009 µM |
| 0.015 µM | 0.053000 µM | 0.279938 µM | 0.563719 µM | **0.005677 µM/s** | 0.573342 µM | 0.009500 µM |

All three integrations: `success=True` ("The solver successfully reached the end of the integration interval."). Sanity check against the paper: predicted NO production 0.0057–0.0171 µM/s sits inside the range the paper itself reports (0.005–0.1 µM/s, per the exposure-page abstract), and scales exactly with eNOS (Fe3) availability — the model's stated conclusion. This prices only the eNOS→NO leg: "if eNOS availability/activation rose X%, NO flux rises proportionally" — nothing upstream (no VEGFR2/Akt) exists in this model.

Full verbatim output: `logs/chen-popel-run-final.txt`; blocked-route logs: `logs/chen-popel-run.txt` (Tellurium), `logs/chen-popel-libcellml.txt`, `logs/chen-popel-myokit*.txt`.

---

## Verdict summary

| Model | Verdict | One-line result |
|---|---|---|
| rbc-oxy 0.3.0 | ✅ **RAN** | CV 1.10 vs 0.39: OER 0.2353 vs 0.2786, extraction penalty 17.82% vs 2.70%, PvO₂ 41.59 vs 38.77 mmHg; NIRS TSI 84.16% vs 83.08% (defaults caveat in §1). No test suite shipped in the wheel. |
| WoundSim 0.1.0 | ✅ **RAN** | growth_factor 0→1 (max): wound unhealed at 300 steps (area 0.499) → healed in 48 steps (area 0.0464, VEGF 16.67, ECM 1.0). |
| Chen & Popel 2006 eNOS | ✅ **RAN** (fallback route) | NO production rate 0.017059 / 0.011363 / 0.005677 µM/s at Fe3 0.045 / 0.030 / 0.015 µM — inside the paper's 0.005–0.1 µM/s range. Tellurium and libCellML routes blocked, exact errors in §3. |

Reproduction scripts: `rbc-oxy/run_rbc_oxy.py`, `woundsim/run_woundsim.py`, `chen-popel/run_chen_popel.py`. Raw logs for every attempt (including failures): `logs/`.
