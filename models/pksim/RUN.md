# PK-Sim / MoBi (Open Systems Pharmacology) — PBPK carrier assessment for BPC-157

**Date:** 2026-12-24 · **Working dir:** `~/workspace/bpc157-prototype/external/pksim/` only
**Verdict: BLOCKED** — no route to a real execution exists in this environment, and every
route was checked and attempted where an attempt was possible. No simulation was run.
No output below is fabricated; every failure is quoted from an actual command.

---

## 1. What PK-Sim is, verified from source

- Repo verified by opening it: https://github.com/Open-Systems-Pharmacology/PK-Sim
  (public, default branch `develop`, commit `ec96606ec0a9cb45b211f1878cf0f3bd7a987b0d`,
  1,671 commits, GPLv2). It is a C#/.NET solution (`PKSim.sln`, `src/`, `.bat` /
  `rakefile.rb` build scripts) — a Windows desktop application for whole-body PBPK.
  Its README confirms the physiology databases it ships (human, mouse, rat, minipig,
  dog, monkey, beagle, rabbit) and that structural modification beyond minor changes
  requires MoBi.
- Suite system requirements, verified from
  https://github.com/Open-Systems-Pharmacology/Suite : the OSP Suite (PK-Sim + MoBi
  desktop) supports **Windows 10 / 11 / Server 2019–2025 only**, installed via
  `OSPSuite-Full.X.Y.Z.exe` with administrator rights. There is no Linux desktop build.

## 2. Routes investigated

| # | Route | Exists? | Usable here? |
|---|---------|--------------|--------------|
| A | PK-Sim / MoBi desktop app | Yes — Windows only (.exe installer, .NET Framework + VC++ redistributable) | **No** — this is a Linux VM, no Wine, no Windows |
| B | PK-Sim CLI (batch processing of PK-Sim projects) | Yes — documented in the Suite manual/FAQ ("Command Line Interface: allows batch processing of multiple projects in PK-Sim") | **No** — it is a component of the Windows suite installation; there is no standalone Linux CLI binary |
| C | R package `ospsuite` (OSPSuite-R) | Yes — the supported scripted/headless route. Verified: https://github.com/Open-Systems-Pharmacology/OSPSuite-R (main, commit `8f8b470…`, GPLv2) | **No** — see §3 |
| D | Python package `ospsuite` on PyPI | **No** — does not exist | Attempted anyway, §3 |
| E | Python package `ospsuite-python` / an OSPSuite-Python repo | **No** — no such PyPI package and no such repo in the OSP GitHub organisation (org listing checked; scripting is R-only, plus a third-party PAGE-2026 abstract mentioning Python *interfaces to databases*, not an OSP Python engine) | Attempted anyway, §3 |
| F | Docker image | No official OSP Docker route found; also moot | **No** — `docker: NOT FOUND` in this VM |
| G | Building PK-Sim / OSPSuite.Core from C# source | Source is public | **No** — requires a .NET SDK/toolchain; `dotnet: NOT FOUND`, `mono: NOT FOUND`; building a 1,671-commit Windows desktop solution on Linux is a port, explicitly out of scope for this assessment |

### Route C in detail — the only real Linux route, and its prerequisites
From the OSPSuite-R README (opened and read in full, 2026-12-24):
- Requires **R ≥ 4.4**, supports Windows / Linux (Ubuntu) / macOS (Apple Silicon).
- **Not on CRAN** (it ships binary files); distributed via the OSP R-universe:
  `install.packages("ospsuite", repos = c(OSP = "https://open-systems-pharmacology.r-universe.dev", …))`
- Requires the `{rSharp}` package and its external dependencies — **.NET 10**
  (current README; older FAQ text still says .NET 8) and, on Windows, the Visual C++
  Redistributable. The package works by creating .NET objects from R.
- Since `ospsuite` ≥ 12.1.0 the package is self-contained (PK-Sim dependencies bundled),
  so *if* R + .NET were present, no separate PK-Sim install would be needed.
- Suite README notes precompiled R packages are available for **Ubuntu 22.04**;
  this VM is **Ubuntu 24.04**.

## 3. What was actually attempted — exact results

Environment captured first-hand in this session (files `env_check.txt`, `apt_policy.txt`
in this directory):

```
OS:      Ubuntu 24.04.5 LTS (Noble), x86_64, kernel 7.0.0-58-generic
Python:  3.12.3, pip 24.0        CPUs: 4        RAM: 7.8 GiB
R: NOT FOUND        Rscript: NOT FOUND
dotnet: NOT FOUND   mono: NOT FOUND   docker: NOT FOUND
/usr/lib/R: No such file or directory
apt-cache policy r-base dotnet-runtime-8.0 dotnet-runtime-10.0  ->  (empty output;
        /var/lib/apt/lists/ contains only 'partial' — no package lists present)
```

Attempts (in a throwaway venv inside this directory, since removed):

```
$ pip install ospsuite
ERROR: Could not find a version that satisfies the requirement ospsuite (from versions: none)
ERROR: No matching distribution found for ospsuite

$ pip install ospsuite-python
ERROR: Could not find a version that satisfies the requirement ospsuite-python (from versions: none)
ERROR: No matching distribution found for ospsuite-python

$ python -c "import ospsuite"
ModuleNotFoundError: No module named 'ospsuite'

$ pip index versions ospsuite
ERROR: No matching distribution found for ospsuite
```
(Logs: `pip_ospsuite.txt`, `pip_ospsuite_python.txt`, `import_ospsuite.txt`.)

The R route could not even be *started*: there is no R interpreter on the machine, so
`install.packages("ospsuite", repos = …R-universe…)` has nothing to run in. Closing that
gap would require, in order: (i) `apt-get update` + a system-wide R ≥ 4.4 install —
Ubuntu 24.04's stock R is below 4.4, so this means adding CRAN's external apt repo;
(ii) a system-wide .NET 10 runtime install from Microsoft's package feed (for `rSharp`);
(iii) accepting that the precompiled OSP binaries target Ubuntu 22.04, not 24.04.
All three are system-level installs outside this task's working directory and scope
("establish the blocker rigorously, not heroically port it"), so they were not performed.

**No PK-Sim/MoBi executable, library, or package was loaded at any point. No physiology
list, no `.pkml` simulation, and no BPC-157 result was produced.**

## 4. BPC-157 compound authoring assessment (assessment only — NOT a run)

If PK-Sim were running, a BPC-157 compound building block would need the following.
PK-Sim has two structural tracks: *small molecule* and *large molecule* (the latter,
Niederalt 2018, adds the two-pore extravasation formalism, lymph flow, endosomal
clearance and FcRn recycling — built for antibodies/proteins, cf. the verified OSP
model-library reports for tefibazumab and BAY 79-4620). BPC-157 at **1,419.5 Da**
(15 amino acids) sits awkwardly between the tracks: far above a typical small molecule,
far below the proteins the large-molecule model was parameterised/validated with.
That choice alone is an assumption that changes the answer.

| Parameter PK-Sim asks for | BPC-157 status |
|---|---|
| Molecular weight | **Known:** 1,419.5 g/mol — the one solid input |
| Is-small-molecule flag / model structure (small vs large) | **Judgement call**, see above; no guidance in literature |
| Lipophilicity (logP/logD) | Not experimentally characterised for BPC-157 in any source used by this project; a computed estimate would be an assumption |
| pKa(s) | Not experimentally characterised; peptide has multiple ionisable residues — computed values would be assumptions |
| Solubility at reference pH | Not characterised under PK-Sim conditions |
| Fraction unbound in plasma (fu) + binding partner | **Unknown** — no human (or systematic animal) plasma-protein-binding measurement found in this project's prior sweeps |
| Hydrodynamic solute radius (large-molecule track) | Not measured; would be estimated from MW |
| FcRn Kd (large-molecule track) | Not applicable/unknown — BPC-157 is not an IgG; the recycling machinery that gives large molecules their half-life in PK-Sim has no measured analogue here |
| Clearance routes & rates: proteolysis/peptidase degradation, renal filtration, hepatic, specific enzymatic processes (Km/Vmax or intrinsic clearance) | **Uncharacterised in humans.** A frequently cited preclinical half-life is < 30 min (from the 2025 HSS systematic review's preclinical summary), but there is no human clearance, no identified protease pathway with kinetic constants, and no renal/hepatic split to enter |
| Intestinal permeability / formulation (if oral route modelled) | Unknown in PK-Sim terms; grey-market products have no characterised formulation |
| Administration protocol (dose, route, schedule) | No established human dose exists to model — published human exposure is 30 people across 3 small uncontrolled studies (per the Oct 2026 systematic review found earlier in this project), none with PK sampling |
| Expression profiles / enzyme & transporter abundances | Only relevant once a clearance *mechanism* is chosen — which is itself the unknown |

**Assessment:** authoring BPC-157 in PK-Sim is technically possible (the compound form
will accept numbers), but every parameter that determines the output — fu, clearance
mechanism and rate, distribution track, dose — would be invented or extrapolated from
rodent injury studies. The resulting concentration–time curve would be a restatement of
those assumptions in PBPK form, not evidence. Human BPC-157 PK is essentially
uncharacterised: no published human study has measured how the compound moves through
the body (no PK sampling in any of the three published human studies). PK-Sim therefore
**cannot currently serve as an evidence-generating carrier for BPC-157**; at best, on a
properly set-up machine, it could be used the same way the project's Twin was used for
other drugs — as an explicit scenario-pricing sensitivity sweep over *assumed* half-life
/ clearance values, labelled as such.

## 5. What would run it properly

Any one of:
1. **Windows 10/11 (or Windows Server 2019+) machine/VM** — install OSP Suite 12.x from
   setup.open-systems-pharmacology.org (admin rights, .NET Framework + VC++ redist as
   bundled), author the compound in the PK-Sim GUI, export `.pkml`, and optionally drive
   it headlessly via the PK-Sim CLI or the R package. This is the vendor-supported path.
2. **Linux workstation set up for OSPSuite-R** — Ubuntu (22.04 is the precompiled-binary
   target; 24.04 would need the stack verified), R ≥ 4.4 from CRAN's repo, .NET 10
   runtime from Microsoft's feed, then `ospsuite` from the OSP R-universe
   (≥ 12.1.0 is self-contained). A `.pkml` exported from a Windows PK-Sim — or a
   snapshot-authored model — can then be loaded with `loadSimulation()` and run with
   `runSimulations()` headlessly. This VM could become such a machine only with
   system-level installs (R, .NET) that were out of scope here.
3. **The user's desktop 'shaman' or any machine where R + .NET can be installed freely**
   would work via route 2, subject to the same Ubuntu-version caveat — but note that
   even a successful install only solves the *software* problem; §4's parameter problem
   (no human BPC-157 PK data) remains the binding constraint on any result.

## 6. Verdict

**BLOCKED** — in this environment, for stack reasons (no R, no .NET, no Docker, desktop
suite Windows-only, no Python package exists, precompiled R binaries target a different
Ubuntu release), *and* independently blocked on data: BPC-157's human pharmacokinetics
are uncharacterised, so no PK-Sim run on any machine could currently produce more than
assumption-driven scenario output.
