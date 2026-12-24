# Open-source model sweep for a BPC-157 simulation stack
**Date:** 2026-12-24 · **Scope:** research only — nothing built, run, or contacted
**Patient context:** high-flow, low-extraction Long COVID — peak extraction 0.542, CTH σ/MTT ≈1.10 (healthy ≈0.39), peak VO₂ 3,150 mL/min at cardiac output 29.38 L/min. Existing stack: Twin v3, gamma-CTH model, rbc-oxy.
**Question:** are there external open models that should replace or augment any layer of the 3-layer prototype (1 growth pattern → 2 vessel-network oxygen extraction → 3 whole-body VO₂)?

**Verification rule used throughout:** a candidate is "verified" only if its repo / database / paper page was opened (`browser.open`), and the URL below is the exact URL from that open. Candidates found in search but not opened — because the browser service hit its 429 rate limit, or GitLab is blocked for direct opens in this environment — are in section (b) or (c), never in (a). No URL, licence, or date has been invented; where a licence was not on the opened page, it says so.

**Headline verdict:** No model anywhere contains BPC-157, a BPC-157 dose, or a human hindlimb. Every "BPC-157 input" below is a *proposed parameter translation* (VEGFR2 %, sprouting rate, capillary density, CTH σ, offloading resistance) that must be labelled an assumption. Two external models genuinely improve on the local prototype: **CASCADE** (Layer 2, but non-commercial licence) and **Microvessel Chaste** (Layers 1+2 in one library). One model the parent already uses — **rbc-oxy** — turns out to be the *only* runnable CTH implementation found anywhere, which strengthens the existing stack rather than replacing it.

---

## (a) Verified and relevant

### 1. CASCADE — vessel-resolved oxygen transport ⭐ Layer 2, best-in-class
- **Verified URL (repo, opened by coordinator):** https://github.com/carlkohnke/CASCADE
- **Paper:** https://www.biorxiv.org/content/10.64898/2026.10.08.757708v1 (bioRxiv 2026.10.08.757708, Kohnke et al., Stanford)
- **Host:** GitHub
- **What it models:** Vessel-resolved O₂ transport at organ scale — screened/Yukawa Green's-function method with Michaelis–Menten cellular consumption embedded, coupled network hemodynamics, phase separation, vessel–vessel and vessel–tissue exchange. Workflow: load/generate vessel architecture → network flow/pressures → vessel O₂ propagation → 3-D tissue O₂ field → viability vs threshold. Claims: thousands of vessels in <1 s, full biventricular human heart in ~2 min on a laptop; validated vs perfused engineered tissue and matched FEM.
- **Language/framework:** Python 3.12 (repo README, opened by coordinator); GPU acceleration (NVIDIA driver listed as requirement).
- **Licence:** **Stanford academic, non-commercial licence** — repo LICENSE; preprint §6: redistribution of software or derivatives requires prior written permission from Stanford University. **Source-available, NOT OSI open-source.** Authors also declare a pending US patent application (No. 19/755,327) on the methods.
- **Activity:** Repo created 2026-09-10; 146 commits, 8 stars, 0 releases (repo page at open, 2026-12-24).
- **Layer:** 2 (extraction)
- **BPC-157-like input:** No drug parameter. A *changed vessel graph*: +X% capillary density, altered diameter/length distribution, homogenised vs clustered flow distribution, plus inlet haematocrit/PO₂, tissue diffusivity, Vmax/KM. This is exactly the even-vs-uneven growth question: same density, different architecture → different tissue oxygenation.
- **Readiness:** **Needs adaptation + licence check.** Off-the-shelf physics for Layer 2, but a skeletal-muscle network must be supplied (its demos are heart/engineered tissue), and the non-commercial terms must be respected.

### 2. Microvessel Chaste — angiogenesis + flow + O₂/VEGF transport in one library ⭐ Layers 1+2 bridge
- **Verified URLs:** https://github.com/jmsgrogan/MicrovesselChaste and (mirror project) https://github.com/Chaste/project_Microvessel ; parent framework https://github.com/Chaste/Chaste (all opened)
- **Host:** GitHub
- **What it models:** Spatial modelling of vascularised tissue (Grogan et al., *Biophys J* 2017): vessel growth/adaptation to mechanical and chemical stimuli, intra-/extra-vascular transport of nutrients, growth factors and drugs, cell proliferation in 3-D; Python interface to C++ solvers. Tutorials include an `AngiogenesisSolver`, off-lattice sprouting rules with sprouting probability, and coupled PDEs for **oxygen and VEGF transport** (tutorial details at search/paper level; the project homepage itself is sparse).
- **Language/framework:** C++ (Chaste/CMake) with Python bindings (PyChaste)
- **Licence:** Chaste itself: **3-clause BSD** (stated on the opened Chaste repo page). Microvessel repo licence field shows "Other (NOASSERTION)" with a `LICENCE.txt` whose text was not displayed — the 2017 paper describes Microvessel Chaste as BSD; **check LICENCE.txt before reuse.**
- **Activity:** Chaste main repo active (8,065 commits, release 2026.1 tutorials referenced). MicrovesselChaste: created 2016-09-28, 298 commits, latest release notes v3.4.3 — ageing but substantial. project_Microvessel mirror created 2024-04-30, 27 commits.
- **Layer:** 1 (growth) + 2 (extraction) — the only verified library that can *grow* a network under VEGF/O₂ feedback and then solve O₂ transport on the grown network.
- **BPC-157-like input:** Sprouting probability (per unit time), sprouting velocity, chemotactic strength toward VEGF, VEGF source field, structural-adaptation/regression parameters. Effect = raise sprouting probability + chemotaxis + velocity by a stated %, read out network density and simulated O₂ delivery.
- **Readiness:** **Needs adaptation** — heavy Chaste build, tumour-oriented examples, no hindlimb example found. Closest to off-the-shelf for the growth→oxygen leg.

### 3. rbc-oxy — CTH + capillary offloading + NIRS forward + Wagner VO₂max ⭐ Layers 2 (compartment) + 3 — already in the patient's stack
- **Verified URLs:** https://github.com/PanosChatzi/rbc-oxy and https://pypi.org/project/rbc-oxy/0.3.0/
- **Host:** GitHub / PyPI
- **What it models:** Erythrocyte O₂/CO₂ metabolism: Hb–O₂ dissociation (incl. Dash et al. 2016), coupled Bohr–Haldane capillary offloading, and in v0.3.0 the Jespersen & Østergaard (2012) **gamma CTH** (`gamma_transit_time_pdf`, `simulate_cth`, functional-shunting penalties, mixed-venous PvO₂), microvascular offloading resistance / effective diffusing conductance, an Hb+Mb CW-NIRS forward model (`predict_nirs_from_capillary`, TSI%/HHb, occlusion simulation), and Fick + **Wagner VO₂max**.
- **Language/framework:** Python 3.9+ (NumPy/SciPy)
- **Licence:** **MIT** (GitHub licence field and PyPI badge agree)
- **Activity:** Repo created 2026-12-01; 19 commits, 6 releases; PyPI 0.3.0 uploaded Dec 8, 2026. **Very new, single-author — validate against its claimed R-companion fixtures before trusting numbers.**
- **Layer:** 2 (CTH compartment) + 3 (whole-body VO₂) + NIRS prediction
- **BPC-157-like input — cleanest mapping of any candidate:** `simulate_cth(mtt_s, cth_s, resistance…)` — a BPC-157-like effect *is* a hypothesised reduction in CTH σ at unchanged/increased flow, and/or reduced offloading resistance → higher OEFmax, lower PvO₂, higher Wagner VO₂max.
- **Readiness:** **Runs off the shelf** (`pip install rbc-oxy`), subject to the newness caveat. **Sweep finding: no other runnable CTH implementation was found anywhere (see negatives) — the original Jespersen–Østergaard work is paper-only. This layer does not need replacing.**

### 4. numPTI-basic + ischaemiaModel — virtual mouse hindlimb ⭐ virtual animal / Layer 1
- **Verified URLs:** https://github.com/lachlan-arthur/numPTI-basic and https://github.com/lachlan-arthur/ischaemiaModel ; paper https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1014970 (Arthur et al., *PLoS Comput Biol* 22(11): e1014970, published Nov 24, 2026)
- **Host:** GitHub
- **What it models:** 3-D in-silico murine hindlimb ischaemia: real micro-CT → vessel bed via ViGiL graphing → flow under a pressure gradient in numPTI → generated collateral bed → femoral occlusion → collateral adaptation, **50% flow recovery after 6 days**, collateral density/diameter matching ex-vivo histology; validated against laser Doppler perfusion imaging (days 0/3/7/14/21) and histology in femoral-ligation mice. numPTI root files (opened page) include `angiogenesis.cpp`, `angioFlow.cpp`, `drugflow.cpp`, `particleflow.cpp`.
- **Language/framework:** C++ and Qt (numPTI); ischaemiaModel repo is **data only** (`dataAvailability/`, LICENSE, README) — the simulator is numPTI-basic.
- **Licence:** ischaemiaModel: **CC0-1.0** (opened page). numPTI-basic: licence field "Other (NOASSERTION)", `LICENSE.txt` present but text not displayed — **do not assert a licence until it is read.**
- **Activity:** Both repos created June 2026; ischaemiaModel 7 commits, numPTI-basic 6 commits, 0 releases. New and minimal — numPTI is explicitly the "*basic* version".
- **Layer:** Virtual animal (growth/arteriogenesis + flow recovery); feeds Layer 2
- **BPC-157-like input:** Collateral generation density, arteriole diameter growth rate, neovascularisation rate, occlusion site, pressure gradient. Readout: LDPI-equivalent distal flow fraction / time-to-50%-recovery vs the paper's untreated baseline. The paper states its tissue chemical-gradient equations are replaceable/extensible — the intended slot for a VEGF-like mediator field.
- **Readiness:** **Needs adaptation, and fragile** (6 commits, Qt GUI heritage, licence text unread). ViGiL (image→graph front-end) has **no separate repo found** — availability unconfirmed.

### 5. Kühn & Checa AngioABM + BioModels MODEL1804030001 — VEGFR1/VEGFR2 sprouting ABM ⭐ signalling→growth (see verification caveat)
- **Paper (verified):** Kühn & Checa, *Front Physiol* 10:288 (2019) — agent-based sprouting angiogenesis integrating VEGFR1 (decoy) and VEGFR2 with Dll4–Notch lateral inhibition; intracellular model 21 variables / 43 parameters, in SBML, "submitted to the BioModels Database and assigned the identifier MODEL1804030001"; simulator code stated in the paper to be at `https://gitlab.com/ModularABM/AngioABM/tree/VEGFR1` under Apache License 2.0 (paper's statement).
- **Verification caveat:** The Frontiers paper page was opened and asserts all of the above. The **GitLab repo page could not be opened** (gitlab.com is blocked for direct opens in this environment) and a direct open of the BioModels entry was rate-limited (429) — so repo status/licence are **paper-asserted, not page-verified**. Highest priority for re-verification.
- **Layer:** Signalling → 1 (growth). VEGFR2 abundance is an explicit variable (Notch represses VEGFR2 expression), so a BPC-157-like effect maps cleanly: +% VEGFR2 expression / reduced Notch repression → sprouting output.
- **Readiness:** **Needs adaptation if verified** — 2-D lattice, tip-cell selection focus; values are developmental, not adult muscle.

### 6. CompuCell3D (CC3D) — multicellular virtual-tissue platform, Layer 1 platform
- **Verified URL:** https://github.com/CompuCell3D/CompuCell3D (opened); project site https://compucell3d.org/
- **What it models:** Multiscale multicellular virtual-tissue environment (Cellular Potts / Glazier–Graner–Hogeweg), C++ with Python bindings; site lists angiogenesis among its application areas and announced **v4.10.0 (Oct 10, 2026)**.
- **Licence:** **MIT** (repo licence field on opened page; note older secondary sources say GPL — the repo's current field is MIT, with a PR in search results about updating the licence to MIT).
- **Activity:** 3,803 commits, created 2013, not archived.
- **The specific model that matters:** Kleinstreuer et al. 2013, *PLoS Comput Biol* — agent-based **vasculogenesis** in CC3D v3.6.0 with VEGF + chemokine + plasminogen-activator signals, capillary plexus formation, ToxCast-mapped molecular targets, predicting an anti-angiogenic drug's effect (paper verified: https://pmc.ncbi.nlm.nih.gov/articles/PMC3616981/). **No code download/repo link was shown on the paper page — the model itself is reference-only unless files are obtained from the authors.**
- **BPC-157-like input:** VEGF field secretion/diffusion/decay, EC chemotaxis coefficient, proliferation/tip-cell parameters. VEGFR2 is not a native variable — represent it as a scaling factor on chemotaxis/proliferation response to VEGF. Inverting Kleinstreuer (built for *disruption*) to a pro-angiogenic agent is a parameter sign-flip, not a validated use.
- **Readiness:** Platform **off-the-shelf**; the BPC-157 vasculogenesis model on it **needs building**.

### 7. PhysiCell — agent-based 3-D multicellular framework, Layer 1 platform
- **Verified URL:** https://github.com/MathCancer/PhysiCell (opened)
- **What it models:** Physics-based agent-based 3-D multicellular simulation (Ghaffarizadeh et al. 2018) with BioFVM multi-substrate diffusion — oxygen and signalling substrates are native. **The opened repo/release pages list NO angiogenesis sample project**; older release notes list "create an angiogenesis sample project / vascularisation module" as *planned future work*. Do not assume one ships.
- **Language/framework:** C++ (OpenMP), XML configuration
- **Licence:** Not shown in the repo-details header of the opened page; the 2018 paper states BSD — **paper-reported, not repo-verified in this sweep.**
- **Activity:** Latest release **1.14.2, Jan 20, 2025**; 1,743 commits, 223 stars.
- **BPC-157-like input:** A custom endothelial agent type must be written (VEGF secretion/uptake, chemotaxis, VEGFR2-scaled proliferation, vessel representation — PhysiCell has no native vessel-network object).
- **Readiness:** **Needs substantial adaptation** — maintained platform, no ready angiogenesis model. Disproportionate for a first stack vs Microvessel Chaste.

### 8. Secomb GreensV4 + NetFlowV2 — Green's-function O₂ transport + network hemodynamics, Layer 2 cross-check
- **Verified URLs:** https://github.com/secomb/GreensV4 and https://github.com/secomb/NetFlowV2 (via org page https://github.com/secomb, opened)
- **What they model:** GreensV4: solute/O₂ transport from a vessel network to a finite tissue volume (Secomb et al. 2004), Hb binding, diameter-dependent intravascular resistance, parameter sweeps via `VaryParams.dat`. NetFlowV2: network blood flow — Pries in-vivo viscosity law, haematocrit phase separation at bifurcations; outputs segment flow/pressure/haematocrit/shear, and the flow field Greens consumes.
- **Language/framework:** C++ (Greens tested with MS Visual C++ 2017)
- **Licence:** **Not OSI.** Greens README: "freely available for non-commercial use, provided appropriate acknowledgement is given; commercial users please contact us." NetFlow README: "free to use at your own risk", no formal licence.
- **Activity:** GreensV4 created 2018-08-14, 11 commits, README updated Jun 15, 2019. NetFlowV2 created 2019-06-15, 8 commits. **Dormant.**
- **BPC-157-like input:** A remodelled `Network.dat` (denser segments, changed flows/haematocrits) — this is where "more, better-distributed capillaries" first becomes flow redistribution, and where functional shunting can be reproduced.
- **Readiness:** **Off-the-shelf as a small-volume reference implementation** — use to cross-check CASCADE on a muscle sub-volume, not as the organ-scale engine.

### 9. Zhao et al. padmodel — multiscale PAD / virtual mouse population, virtual-animal signalling layer
- **Verified URLs:** paper https://pmc.ncbi.nlm.nih.gov/articles/PMC8807862/ (Zhao et al., *JACC Basic Transl Sci* 7(1):28–50, 2022, CC BY); code https://github.com/czhaoqsp/padmodel (URL from the paper's reproducibility statement, repo opened by child agent)
- **What it models:** Multiscale systems-biology model of mouse hindlimb-ischaemia perfusion recovery — intracellular signalling, cellular (myocytes, endothelial cells, macrophages incl. M1/M2 spectrum), tissue perfusion; a **virtual mouse population** used to screen interventions in silico, one prediction (necrosis inhibition) later confirmed in real mice.
- **Language/framework:** SBML (XML) + MATLAB script
- **Licence:** None visible on the opened repo page.
- **Activity:** Repo created 2021-03-15; **1 commit**, single file `sample model code_compiled.rar`. Weak deposit.
- **BPC-157-like input:** A pro-recovery intervention node — enhanced VEGF/EC-survival signalling, reduced necrosis, shifted macrophage-polarisation kinetics — run across the virtual population for a distribution of recovery trajectories. Best verified vehicle for a *mechanism-level* (not geometry-level) BPC-157 hypothesis.
- **Readiness:** **Needs adaptation / partly reference** — expect reconstruction from paper + supplement.

### 10. Chen & Popel eNOS/NO CellML models — Physiome Model Repository, signalling (NO leg only)
- **Verified URL:** https://models.cellml.org/exposure/978eebb4d528a260455736d969b85c88 (Chen & Popel 2006, opened) — plus the 2007 NOS1/NOS3 companion at models.cellml.org / models.physiomeproject.org (search-verified pages)
- **What they model:** Biochemical kinetics of NO synthesis by eNOS (2006: predicted microvascular NO production 0.005–0.1 µM/s, attributed mainly to low microvascular eNOS expression; runs in OpenCell/COR, mathematically consistent with the paper) and NO release/transport for NOS1 vs NOS3 (2007). The 2006 model's graphs are reproduced by varying the eNOS Fe3 variable (0.045/0.030/0.015 µM).
- **Language/framework:** CellML 1.1
- **Licence:** Not stated on the opened exposure page.
- **Activity:** Legacy/archival (model files 2007–2010; SED-ML added 2016 for the 2006 workspace).
- **Layer:** Signalling — **only the eNOS→NO leg** of VEGFR2–Akt–eNOS. No VEGF/VEGFR2/Akt CellML model was found in PMR (see negatives).
- **BPC-157-like input:** eNOS concentration / substrate availability — i.e. it can price "if Akt–eNOS activation rose X%, NO flux would be Y", nothing upstream of eNOS.
- **Readiness:** **Reference / component only.**

### 11. PK-Sim / MoBi (Open Systems Pharmacology) — peptide PBPK/QSP carrier
- **Verified URL:** https://github.com/Open-Systems-Pharmacology/PK-Sim (opened); suite https://github.com/Open-Systems-Pharmacology/Suite
- **What it models:** Whole-body PBPK (PK-Sim) with physiological databases for human, mouse, rat and other species, and explicit small- vs large-molecule model structures; MoBi for full structural/QSP extension. R interface via OSPSuite-R.
- **Language/framework:** C# (.NET), R packages
- **Licence:** **GPLv2** (README on opened Suite/PK-Sim pages; repo licence field shows NOASSERTION)
- **Activity:** PK-Sim updated Dec 16, 2026 (org listing); 1,671 commits, 19 releases.
- **Layer:** PBPK (exposure), upstream of everything — answers "what concentration reaches muscle, for how long", *if* parameters existed.
- **BPC-157-like input:** A Compound definition for a 1,419.5 Da peptide: MW, fraction unbound, proteolysis/renal clearance, permeability, route (oral/SC/IV). **None of these is characterised for BPC-157 in humans — every value would be assumed.** Half-life <30 min is reported only from preclinical work in reviews.
- **Readiness:** **Off-the-shelf engine, needs full parameterisation.** Worth doing only if an exposure time-course is needed; it cannot rescue the missing human PK.

### 12. Tellurium / libRoadRunner (and COPASI) — SBML engines for a hand-built signalling layer
- **Verified URLs:** https://github.com/sys-bio/tellurium and https://github.com/sys-bio/roadrunner (opened); alternative https://github.com/copasi/COPASI
- **What they model:** Nothing themselves — Tellurium (Python, **Apache-2.0**) is an SBML authoring/simulation environment bundling libRoadRunner (C/C++, Apache-2.0 per README); COPASI (C++, **Artistic-2.0**) adds parameter estimation. These are how you would *run* MODEL1804030001 or a hand-built VEGFR2–Akt–eNOS ODE model (e.g. Wu & Finley — see (b)).
- **BPC-157-like input:** The SBML model itself: BPC-157 concentration → VEGFR2 activation → Akt/eNOS, all kinetics supplied by the modeller.
- **Readiness:** **Off-the-shelf engines; the model must be authored.** Pick one engine, not several.

### 13. WoundSim — wound-healing ODEs with a ready-made angiogenic input knob
- **Verified URL:** https://pypi.org/project/woundsim/ (PyPI page opened; its GitHub repo https://github.com/HassDhia/woundsim could not be direct-opened — 429)
- **What it models:** Four Gymnasium environments wrapping literature wound-healing ODE models. `WoundIschemic-v0` (Xue/Friedman/Sen 2009, simplified): variables [wound_area, oxygen, VEGF, macrophages, fibroblasts, ECM], **actions `[revascularization, growth_factor]` in [0,1]**. `WoundHBOT-v0` (Flegg et al.): [capillary_tips, sprouts, oxygen, wound_area].
- **Language/framework:** Python (NumPy/SciPy/Gymnasium) · **Licence:** MIT (PyPI page) · **Activity:** v0.1.0 uploaded Apr 21, 2026 — single-author 2026 package, unvalidated re-implementations; treat accordingly.
- **Layer:** Signalling/tissue-repair (wound, not muscle extraction)
- **BPC-157-like input:** The only verified candidate with a ready angiogenic knob: map the hypothesised effect onto `growth_factor`/`revascularization`. Endpoint is wound closure — a proxy, not extraction.
- **Readiness:** **Needs adaptation** — ODE cores reusable, RL wrapper irrelevant.

### 14. phydev/angio — Travasso phase-field tumour angiogenesis, Layer 1 (parameterised)
- **Verified URL:** https://github.com/phydev/angio (opened by child agent; header returned an anomalous `https://@github.com/phydev/angio` — canonical form used here is the one the child reported from the repo itself)
- **What it models:** 3-D phase-field sprouting angiogenesis (Travasso et al. 2011; Moreira-Soares et al., *Sci Rep* 2018) with coupled blood flow, branch/anastomosis/diameter measurement, and explicit oxygen (`diff_oxy_length`); hypoxia drives VEGF sources.
- **Licence:** **GPL-2.0** (repo details) · **Activity:** created 2015-10-15, 117 commits, 1 release; recency not visible.
- **BPC-157-like input — unusually explicit knobs:** `vegf_c` (VEGF concentration for branching, 0.09), `vegf_p` (for max proliferation, 0.30), `prolif_rate` (1.00), `chi_chemiotactic_resp` (800), `max_number_of_tip_cells` (4000). VEGFR2-sensitisation proxy = lower `vegf_c`, raise `prolif_rate`/chemotaxis.
- **Readiness:** **Needs adaptation** — tumour/hypoxia context, parameter values not transferable to muscle.

### 15. Smaller verified Layer-1 / Layer-2 items
- **SamDozer/2D-Tumor-Angiogenesis-Simulation** — https://github.com/SamDozer/2D-Tumor-Angiogenesis-Simulation (opened). Python/Jupyter, **MIT**, created 2024-10-09, 55 commits, Zenodo-archived. Continuum vessel-density ("irrigation") model; its own README sensitivity analysis finds angiogenesis rate, vessel ceiling and nutrient ratio control the benefit — and admits sprouts advance 70–180× slower than measured. **Toy/sanity-check only.**
- **CancerModeling/Angiogenesis3D1D** — https://github.com/CancerModeling/Angiogenesis3D1D (opened). 3-D phase-field + 1-D vessel network, C++/PETSc/libMesh, **Boost-1.0**, created 2021-05-06, 11 commits — dormant, no VEGF knob described. **Reference only.**
- **Beard Lab VQmodel** — https://github.com/beards-lab/VQmodel (opened). MATLAB multi-scale V/Q + vascular-network O₂ transport in rat lung; no licence stated; 7 commits, dormant. Value = network-generation code + RBC transit-time handling. **Reference/parts donor (pulmonary, not muscle).**
- **O2RBC** — https://github.com/ETHZ-CFD-MS/O2RBC (opened). OpenFOAM extension for O₂ transport from individual moving RBCs, **GPL-3.0**, 1 commit (2017) — code dump. **Reference only** (micro-detail ground truth for CTH effects).
- **mrgsolve** — https://github.com/metrumresearchgroup/mrgsolve (opened). R/C++ ODE simulation with a built-in human PBPK example (Jones & Rowland-Yeo 2013, incl. muscle Kp/flow parameters), **GPL-2.0**, 3,880 commits. **PBPK alternative to PK-Sim if the stack is R-scripted.**
- **MCX** — https://github.com/fangq/mcx (opened). GPU Monte-Carlo light transport in tissue, GPLv3 per README. **NIRS optical forward model only** — a BPC-157 effect enters only via Hb/HbO₂ concentrations supplied by another model (e.g. rbc-oxy). Probably overkill vs rbc-oxy's compartment NIRS model.
- **Morpheus vascular patterning (Köhn-Luque et al. 2011)** — publication page verified: https://Morpheus.gitlab.io/publication/2011/09/19/early-embryonic-vascular-patterning-by-matrix-mediated-paracrine-signalling-a-mathematical-model-study/ — coupled CPM + reaction-diffusion vasculogenesis driven by VEGF–ECM binding, matched to quail-embryo images. Morpheus platform: GitLab-hosted, BSD-3-Clause per its Homebrew formula / project pages (platform repo itself not opened — GitLab blocked). Embryonic patterning; **reference/adaptation candidate**, and its model-repo example (ID M0032 in search results) was not opened.

---

## (b) Verified but tangential / scaffold-only

- **Reactome R-HSA-5218920 "VEGFR2 mediated vascular permeability"** — https://reactome.org/content/detail/R-HSA-5218920 (opened, **CC0**). A curated *pathway*, not a kinetic model — but it is the correct wiring diagram for VEGFR2 → PI3K/PLCγ → **Akt phosphorylation of eNOS → NO**, i.e. the scaffold any hand-built signalling model should follow. Its page cross-references BioModels IDs BIOMD0000000467/0468/0581/0883 — **none of those pages was opened; do not cite them as verified VEGF–eNOS models.**
- **Karagiannis & Popel 2006 (CellML, PMR)** — https://models.cellml.org/exposure/b5ddf62f58c911e794174d61f9aedf61/karagiannis_popel_2006.cellml/source_text (opened). Tip-endothelial-cell MMP-2/MT1-MMP collagen proteolysis, CellML 1.0, runs in COR/PCEnv, no licence stated, 2007 file. Angiogenesis-adjacent effector biology only — no VEGFR2, no NO.
- **BioSigClass_NIRS** — portal page opened: https://researchportal.northumbria.ac.uk/en/publications/biosigclassnirs/ (repo https://github.com/DMegaritis/BioSigClass_NIRS not direct-opened, 429; software DOI 10.5281/zenodo.15650213). ML/DL classifier of vastus-lateralis NIRS traces, post-hospitalised Long COVID vs healthy. **Not a forward model** — useful only as a validation target ("does the trace still classify as post-COVID?").
- **NIRFASTerFF** — https://github.com/milabuob/nirfaster-ff (opened). FEM photon-diffusion forward modelling, "BSD" per README, 14 commits. Alternative optical layer to MCX; models no extraction physiology.
- **SimVascular (SimTK)** — https://simtk.org/projects/simvascular (search-verified). Macro-vascular CFD from imaging; wrong scale for capillary extraction. No SimTK-hosted muscle-oxygenation/wound model was returned by any search.
- **Zenodo VEGF-A spheroid CompuCell3D dataset** — https://zenodo.org/records/4390920 (search-verified). VEGF-A dose → endothelial lumen formation, hybrid in-vitro/in-silico, simulation *data* + CC3D code for spheroid self-assembly. Tangential geometry (engineered spheroids), but a rare example of a VEGF-dose-parameterised CC3D model with deposited code.

---

## (c) Searched for but NOT found — explicit negatives

**BPC-157-specific (the core negative):**
1. **GitHub** — searches `"BPC-157" OR "BPC157" repository code`, `BPC-157 pentadecapeptide GitHub model code`, `"BPC157" GitHub repository simulation pharmacokinetic`: returned **only** telehealth pricing indexes, peptide clinic directories, protocol trackers/encyclopaedias, and MCP servers listing BPC-157 as one of many compounds. **No PK, PBPK, QSP, SBML, docking, or physiological model repo.**
2. **GitLab / OSF / SimTK** — `"BPC-157" site osf.io OR site gitlab.com OR site simtk.org` and `"BPC-157" Zenodo OR OSF OR GitLab`: **zero hits** from those hosts.
3. **BioModels** — `BPC-157 BioModels database model`, `site biomodels.ebi.ac.uk BPC-157`, `"pentadecapeptide" BioModels OR SBML OR COPASI model`: **no BioModels entry**. Caveat: a direct open of the BioModels homepage/entry pages was rate-limited (429), so this negative rests on the web searches above, not a completed in-database UI search.
4. **Zenodo** — BPC-157 records found are **narrative-review PDFs only** (one opened: https://zenodo.org/records/20767544, a 2026 sports-medicine review, single PDF, no software/dataset/model file) plus a telehealth price dataset. **No software/model record.**
5. **ModelDB** — `ModelDB VEGF VEGFR2 eNOS model`: **no ModelDB entry at all** (expected — ModelDB is neuron-focused).
6. **The entire BPC-157 modelling footprint is two docking preprints, no code:** (i) Schlosser 2025, SH3/Src-family docking + fusion-protein tool, https://doi.org/10.21203/rs.3.rs-8167242/v2 (PDF opened; no repo/SBML/parameters linked); (ii) Zhang et al. 2025, FBXO22→BACH1 stabilisation driving angiogenesis, https://doi.org/10.21203/rs.3.rs-7543150/v1 (PDF opened; MOE docking S score −10.1, SPR KD 1.0×10⁻⁷ — the most concrete quantitative anchor found anywhere for BPC-157, and it is a binding constant, not a dose–response).

**Signalling layer:**
7. **Physiome/CellML** — `CellML Physiome Repository VEGF angiogenesis model`, `site models.physiomeproject.org VEGF`: **no VEGF, VEGFR2, or Akt CellML model**; only the eNOS/NO models (§a.10) and the MMP tip-cell model (§b). 
8. **BioModels VEGF→eNOS kinetic model** — `BioModels BIOMD VEGF angiogenesis`, `BioModels VEGFR2 VEGF eNOS angiogenesis SBML`: no directly indexed BioModels page returned. Two models that *would* fill this layer are **paper-verified but code-unverified**: **Wu & Finley 2020** (*J Clin Med* 9(5):1255 — mechanistic VEGF→Hsp90/CaM/Akt/eNOS model, supplements listed as BioNetGen + SBML + ODE list; files not opened) and **Bazzazi et al. 2018** (*Front Physiol* 9:644 — VEGF–Akt–eNOS with TSP1-accelerated VEGFR2 degradation; code availability not verified). Also demoted: Wei et al. 2011 BioModels MODEL1102210000 (VEGF/endothelial *permeability*, mirror page not opened) and Bianchi 2015 BIOMD0000000722 (*lymph*angiogenesis in wounds — wrong vasculature).

**Extraction / CTH layer:**
9. **Standalone Jespersen–Østergaard CTH code** — `"Jespersen Ostergaard" capillary transit time heterogeneity code github OR zenodo` and `github "simulate_cth" OR "capillary transit-time heterogeneity"`: **no repository for the original work (paper-only, 2012/2015). The only runnable gamma-CTH implementation found is inside rbc-oxy (§a.3).**
10. **Monte-Carlo transit-time models** — searches surfaced papers only (e.g. a Monte-Carlo transit-parameter analysis inside a cerebral IEEE TMI study), **no linked public code verified**. (The Ahmad et al. Monte-Carlo model screened by the parent on Dec 10 remains paper-only as far as this sweep could verify.)
11. **Original Beard–Bassingthwaighte network code** — the 2001 "Modeling Advection and Diffusion of Oxygen in Complex Vascular Networks" lineage has **no located repository**; it survives in usable form only via Secomb's Green's-function code (§a.8), Beard's pulmonary VQmodel (§a.15), and the Dash Hb model inside rbc-oxy.
12. **CASCADE via search** — web/GitHub searches for CASCADE + oxygen/Kohnke returned **no repo** (only unrelated CASCADE projects); the repo URL was recovered only from §6 of the opened preprint full text. Anyone searching for it by name will miss it.
13. **GitLab oxygen-network solvers** — `"oxygen transport" solver gitlab microvascular network`: **none found** (all candidates were GitHub-hosted). GitLab direct opens are also blocked in this environment, so GitLab coverage is search-level only — a stated gap.

**Virtual animal:**
14. **ViGiL as a separate repo** — `"lachlan-arthur" ViGiL github`: **none**; the PLoS data-availability statement lists only ischaemiaModel + numPTI-basic.
15. **Other hindlimb-ischaemia models with public code** — `hindlimb ischemia computational model mouse angiogenesis open source GitHub`, `rat hindlimb ischemia model github code`, Peirce-lab queries: beyond Arthur (§a.4) and Zhao (§a.9), **none with verified downloadable code**. The Peirce-lab hASC/muscle-ischaemia ABM (Bailey et al. 2009) is catalogued on CoMSES with **"Model code not found."** No SourceForge or GitLab hindlimb model was found.
16. **Muscle-NIRS forward models on GitHub** — `github NIRS muscle oxygenation forward model Moxy SmO2 simulation code`: returned analysis/classifier code and sensor-design papers, **no physiological muscle-extraction forward model** other than rbc-oxy's NIRS module. The R package `mnirs` (jemarnold/mnirs, CRAN/GitHub, search-verified) is data processing, not a forward model.

---

## Recommendation for the prototype (what to replace / augment / keep)

| Layer | Keep local? | External candidate | Action |
|---|---|---|---|
| PBPK (exposure) | n/a | PK-Sim/MoBi (§a.11) or mrgsolve (§a.15) | Only if an exposure time-course is wanted; every BPC-157 parameter must be assumed — low information gain |
| Signalling (VEGFR2→Akt→eNOS) | — | Kühn & Checa SBML (§a.5) + Wu & Finley SBML (§c.8), run in Tellurium/COPASI (§a.12); Reactome (§b) as wiring check; Chen–Popel (§a.10) for the NO leg | **Re-verify the two SBML deposits first** (GitLab/BioModels opens were blocked/rate-limited) |
| 1 Growth pattern | Prototype is adequate for σ/d pricing | **Microvessel Chaste (§a.2)**; numPTI (§a.4) for the animal version; phydev/angio (§a.14) for explicit VEGF knobs | Augment with Microvessel Chaste if spatial growth (even vs clustered) must be *generated* rather than imposed |
| 2 Extraction | CTH compartment: **keep rbc-oxy (§a.3)** — nothing better exists | **CASCADE (§a.1)** for vessel-resolved spatial extraction; Secomb Greens/NetFlow (§a.8) as cross-check | Augment, don't replace: CASCADE answers "does this *architecture* extract better?", rbc-oxy answers "what does this σ do to VO₂/NIRS?" |
| 3 Whole-body VO₂ | Twin v3 / rbc-oxy Wagner | None found that improves on these | Keep |
| Virtual animal | — | Arthur numPTI + ischaemiaModel (§a.4); Zhao padmodel (§a.9) for mechanism-level screening | Use Arthur as the in-silico version of the Hsieh hindlimb experiment; expect engineering effort and an unread licence |

**Bottom line:** Covering our bases changed two things and confirmed the rest. (1) CASCADE is real, public, and better than a home-built Layer 2 — but it is non-commercial Stanford-licensed, patent-noticed, and needs a muscle network we don't have. (2) Microvessel Chaste is the one library that natively couples growth + flow + O₂/VEGF, and is the strongest candidate to *generate* the even-vs-uneven networks the prototype currently imposes by hand. Everything else either confirms the existing stack (rbc-oxy is the only CTH code in existence, as far as this sweep could find) or confirms the original problem: **there is no BPC-157 model, parameter, or dose–response in any open repository — the drug enters every one of these models as a labelled assumption.**
