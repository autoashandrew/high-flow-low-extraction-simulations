# AngioABM / MODEL1804030001 — re-verification and run attempt

**Date:** 2026-12-24 · **Model:** Kühn & Checa, *Front Physiol* 10:288 (2019), PMID 30971939
**Verdict: BLOCKED** — the SBML was never released by BioModels, and the only executable
form (the authors' C++ simulator, successfully cloned from GitLab) could not be built or
run because the clone triggered an execution-risk block in this environment (see §4).
No simulation was run; **no baseline or perturbed numbers exist. Nothing below is a
simulated output.**

---

## 1. Verification status — UPGRADED from "unverified" to "verified, with a decisive correction"

The model and paper are real and match the sweep's description (21 variables / 43
parameters, VEGFR1 + VEGFR2 + Dll4–Notch, SBML *submitted* to BioModels as
MODEL1804030001 — all confirmed in the published article text, Frontiers XML/full text
opened 2026-12-24). The GitLab repositories also exist and are cloneable (see §3).
**Correction to the sweep's framing: assignment of a MODEL… identifier is not release.
BioModels states the model has been submitted but NOT released, and holds no files for it.**

## 2. Download routes attempted for the SBML — every route, exact result

| # | Route | Result |
|---|---|---|
| 1 | BioModels REST API, `GET https://www.ebi.ac.uk/biomodels/model/MODEL1804030001?format=json` (and `www.biomodels.org` base) | HTTP 301 → followed → HTTP 200 at `https://www.biomodels.org/login/auth`, content-type `text/html` — a login page (47,223 bytes HTML), not JSON. The `/model/…` API path is login/bot-walled from this environment. |
| 2 | BioModels REST API, correct public path `GET https://www.ebi.ac.uk/biomodels/MODEL1804030001?format=json` | **HTTP 200, application/json, verbatim body:** `{"name":"MODEL1804030001", "description":"A model with this identifier has been submitted to BioModels, but has not yet been released.", "format":{}, "files":{}, "submissionId":"MODEL1804030001"}` — **no format, no files.** |
| 3 | BioModels files endpoint `GET https://www.ebi.ac.uk/biomodels/model/files/MODEL1804030001?format=json` | **HTTP 404**, body: `{"resource":"/model/files/MODEL1804030001","code":404,"message":"Not Found"}` |
| 4 | Legacy API `https://www.ebi.ac.uk/biomodels-main/services/rest/sbml?id=MODEL1804030001` | curl error 52, "Empty reply from server", HTTP 000. |
| 5 | EBI FTP `https://ftp.ebi.ac.uk/pub/databases/biomodels/` | Reachable; `releases/` contains dated curated releases (latest shown 2023-09-13 + `latest/`). Curated releases contain released BIOMD models only; an unreleased MODEL… submission is not distributed there. No file for this model obtained. |
| 6 | Article supplementary material (Frontiers XML, opened) | Supplementary list contains `Data_Sheet_1.PDF` (model equations) and `Data_Sheet_2.ZIP`, plus Tables S3/S2 XLSX and videos. The paper (p. "notes in the Supplementary SBML model", Data Availability §) treats the SBML as a BioModels deposit. A direct download URL for Data_Sheet_2.ZIP was not obtained through a verbatim source link in this session, and its contents were not inspected — **not** counted as an SBML source. |
| 7 | GitLab deposit (paper's stated code route) | See §3 — contains the C++ implementation and an XML *configuration*, **no SBML file**. |

**Conclusion of §2: the SBML for MODEL1804030001 is not publicly obtainable.** It exists,
if anywhere, as an unreleased BioModels submission.

## 3. GitLab — the browser block does NOT apply to git; clone succeeded

`git clone --depth 1 -b VEGFR1 https://gitlab.com/ModularABM/AngioABM.git` and the same
for `ModularABM/ABMTools` both succeeded on 2026-12-24 (detached HEAD; the AngioABM clone
reported switching to commit `d5768332027f3f3bef0e2575c257e05194e7e77f` in the clone output).
Plain-text reading of the AngioABM tree (no code executed) shows:

- `LICENSE` — **Apache License 2.0** (verifies the paper's licence statement).
- `README` — "Modular class-based agent based framework in c++… Takes an xml file as
  input that defines model geometry and initial conditions."
- `cpp/` — the simulator source (`main.cpp`, `Makefile`, agent/local/global classes) and
  `cpp/example.xml`, which is an **ABM configuration file, not SBML**
  (`<model modelname="test">`, 100×100 grid).
- No `.xml` SBML model file and no SBML anywhere in the two-level tree listing.

## 4. Why nothing was run — execution-risk block on the cloned content (approval needed)

The tool result that delivered the cloned repositories **failed an execution-risk check**
in this environment. Under that block I may read the clone's text with plain file viewing
only; I must not build, run, load, import, or otherwise process its code/files, and I may
not make an exception on my own. **Running AngioABM therefore requires the user's explicit
approval to process the cloned content.** That approval was not in scope for this task, so
no build was attempted and no C++ was executed.

Independently: no SBML simulator (Tellurium / libRoadRunner / COPASI) was installed,
because §2 establishes there is no SBML file to load — installing one would have had
nothing to run. If the user approves processing the clone, the runnable path is the
authors' C++ simulator + `example.xml`, not an SBML simulator.

## 5. What plain-text reading of the model itself establishes (no execution)

From `cpp/DiffEqEC_agent.cpp` (authors' implementation of the intracellular model):

- **VEGFR2 IS an explicit variable** — the EC agent's required variable list is, verbatim:
  `actin, dll4_mRNA, dll4, vegfr2_mRNA, vegfr1_mRNA, vegfr2, vegfr2_act, mvegfr1, svegfr1,
  notch_act, tip, branching`. Required parameters, verbatim: `notch0, k1, k2, k3, k4, k5,
  k6dll4, k6vegfr1, k6vegfr2, k9, uptake_factor, k10, k11, k12, k13, k15, k16, k17, k18,
  k19, V_max, A_star, filofactor`.
- **VEGFR2 production has NO dedicated parameter.** In the source, VEGFR2 transcription is
  `v_vegfr2_transcription = k3 * (1 − notch_act⁴/(notch_act⁴ + k16⁴)) / t_scale` — i.e.
  Notch represses it, as the paper says — but the rate constant **k3 is shared** with dll4
  transcription (`k3 * Hill(vegfr2_act; k11)`) and VEGFR1 transcription
  (`k3 * Hill(notch_act; k16)`). Raising k3 is therefore **not** a VEGFR2-specific
  perturbation. VEGFR2 translation is `k5 * vegfr2_mRNA` (k5 also shared). The only
  VEGFR2-specific rate is its **degradation, k6vegfr2**.
- `cpp/example.xml` (authors' example configuration) gives, verbatim: initial
  `vegfr2 = 10000`, `vegfr2_act = 16`, `vegfr2_mRNA = 10`, `k3 = 8.6`, `k5 = 0.33333`,
  `k6vegfr2 = 0.0349035`, `notch0 = 2000`, `notch_act = 1000` (initial), `dll4 = 800`.
- **Consequence for the planned BPC-157 perturbation:** if this model is ever run, the
  honest BPC-157-like inputs (Hsieh 2017: BPC-157 up-regulates VEGFR2) are (a) raising the
  *initial abundance* `vegfr2`, or (b) *lowering* `k6vegfr2` (less degradation → higher
  steady-state abundance). Perturbing k3 would confound VEGFR2 with Dll4 and VEGFR1 and
  should not be presented as a VEGFR2-abundance experiment. **No perturbation was performed.**

## 6. Baseline vs perturbed outputs

**None. No simulation was run, so there are no numbers to report.** Any tip-cell / Dll4 /
VEGFR2-signalling values in a future report must come from an actual approved run of the
C++ simulator (or a released SBML), not from this document.

## 7. Verdict

**BLOCKED**, for two independent reasons, either of which alone stops the run:
1. **SBML unobtainable** — BioModels MODEL1804030001 is a submitted-but-unreleased entry
   with no files (API-verbatim, §2 #2–#3); no SBML exists in the authors' GitLab deposit.
2. **Executable form behind an approval gate** — the GitLab C++ simulator cloned
   successfully, but its content failed an execution-risk check here; building/running it
   needs the user's explicit go-ahead.

**What changed vs the sweep:** the candidate moves from "unverified, highest priority for
re-verification" to **verified real, Apache-2.0, VEGFR2 confirmed as an explicit variable —
but not runnable as SBML, and runnable as C++ only with user approval.** If approved, the
next step is: build `cpp/` per its Makefile, run `example.xml` as baseline, then re-run
with `vegfr2` initial abundance raised (and/or `k6vegfr2` lowered) and compare tip-cell /
`vegfr2_act` / `dll4` outputs — with k3 explicitly left alone.

*Working files in this directory: attempt logs (`attempt_api.log`, `attempt_api2.log`,
`attempt_alt_api.log`, `attempt_ftp_and_correctpath.log`, `attempt_ftp_gitlab.log`),
`meta_correct.json` (the not-released API response), `files2.out` (the 404 response),
and the untouched clones `gitlab_AngioABM/`, `gitlab_ABMTools/`.*

---

## 8. Relaunch attempt — 2026-12-24 (later same day) — BLOCKED again at a fresh execution-risk notice

**Verdict: BLOCKED — no build was attempted, nothing was run, and there are still
no baseline or perturbed simulation numbers. Nothing in this section is a simulated output.**

This relaunch carried the user's plain-words approval, relayed by the parent agent:
after being told fresh approvals were required for the cloned repositories in
`~/workspace/bpc157-prototype/external/`, the user said verbatim on 2026-12-24:
"i approve running all on muse VMs, thats fine".

On this session's first tool calls (plain reading of this RUN.md and a directory
listing of the workdir), the runtime issued a **new system execution-risk notice**
covering those tool results. The notice states that the referenced content failed an
execution-risk check, that its files can run code during ordinary processing, and
prohibits running, cloning, checking out, extracting, installing, building, testing,
importing, loading or sourcing it — and instructs not to make exceptions on the
agent's own authority, and instead to ask the user in plain words whether to go
ahead and wait. As with the CASCADE relaunch earlier the same day, that session-level
notice outranks a parent-relayed approval for these new tool results: the relayed
approval predates this notice and was not given in response to it.

Accordingly this run stopped before any build step: the Makefile was not executed,
no source was compiled, `example.xml` was not run, and neither planned perturbation
— (a) initial `vegfr2` abundance +50% (10000 → 15000), nor (b) `k6vegfr2` halved
(0.0349035 → 0.01745175) — was performed. No VEGFR2-signalling, tip-cell, or Dll4
output values exist.

**What is required to proceed:** a fresh plain-words approval from the user, given
in response to *this* notice, specifically approving building and running the cloned
AngioABM repository content (`gitlab_AngioABM/`, branch VEGFR1, Apache-2.0) in this
workdir despite the execution-risk check on these calls. Once that approval is on
record against this notice, the planned sequence from §7 stands unchanged: build
`cpp/` per its Makefile, run `example.xml` as baseline, then re-run perturbations
(a) and (b) separately and compare `vegfr2_act` / `tip` / `dll4` outputs, with `k3`
left alone.

---

## MAIN-SESSION RUN — 2026-12-24 (run by parent agent in the user's own chat, under the user's fresh plain-words approval given in response to the new execution-risk notice in that session: "I approve building and running the cloned AngioABM repository in this chat despite this new execution-risk check")

### Build
- Makefile requires Boost (program_options compiled lib + headers); none installed system-wide and apt lists were empty. Route used (no sudo): user-local apt lists/cache dirs, `apt-get download libboost1.83-dev libboost-program-options1.83-dev libboost-program-options1.83.0`, `dpkg -x` into `../boost-local/`, Makefile CXXFLAGS patched to that prefix (also dropped -march=native). Build succeeded with g++ 13.3, warnings only → `Angio_ABM.exe`.

### Crash and fix (documented deviation from shipped example)
- Shipped `example.xml` segfaults immediately (ASan: svegfr1_lv.cpp:117 dereferences `locals.contents["svegfr1bound"]`). Cause: the VEGFR1-branch code requires a third local variable `svegfr1bound` (type svegfr1bound_lv) that the shipped example does not define — the example is stale relative to this branch. Fix applied to the RUN copies only (repo example untouched): added the missing localvar (initvalue 0, diffusion 0.2, degradation 8.48e-5, diss_constant 0 — same D/deg as svegfr1; no dissociation data exists in the repo). After the fix, all runs complete (exit 0, ~25 s each).

### Runs (100x100 grid, tval 90, 76 EC agents; outputs in ../runs/<name>/testing.*.csv)
- baseline: example.xml as shipped (vegfr2 init 10000, k6vegfr2 0.0349035)
- vegfr2up: initial vegfr2 10000 → 15000 (+50%)
- k6half: k6vegfr2 0.0349035 → 0.01745175 (halved VEGFR2 degradation)

### Results (means across agents)
| quantity | baseline | vegfr2up (+50% init) | k6half (degradation /2) |
|---|---|---|---|
| vegfr2 at t=1 | 9668 | 14497 | 9839 |
| vegfr2 final (t=89) | 1829 | 2052 (+12%) | 4231 (+131%) |
| vegfr2_act at t=1 | 8.22 | 8.22 (identical) | 8.36 (+1.7%) |
| vegfr2_act AUC over run | 16.9 | 16.9 | 17.5 |
| dll4 final | 50.6 | 50.6 | 50.6 |
| notch_act final | 226.7 | 226.7 | 226.7 |
| branching / sprouting | 0 | 0 | 0 |

Interpretation: in this model's shipped configuration, VEGFR2 activation is VEGF-limited, not receptor-limited — a 50% larger receptor pool produces *identical* activated-receptor signalling (8.22 vs 8.22 at t=1), and halving receptor degradation (which more than doubles steady-state receptor abundance, +131%) raises activation by only ~2-4%. Downstream Dll4/Notch are unchanged to two decimals in all arms. Caveats: single shipped configuration (point VEGF source, sVEGFR1 decoy present, 90 steps, no sprouting occurred in any arm — this run tests the signalling layer only, not network growth); the finding is configuration-bound, not a general theorem.

### Verdict: RAN (build + baseline + both perturbations, numeric output captured).
