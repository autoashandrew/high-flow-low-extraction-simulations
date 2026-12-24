# Microvessel Chaste — run attempt log

**Date:** 2026-12-24 · **Task:** attempt to RUN Microvessel Chaste (Layers 1+2 candidate) for the BPC-157 capillary-growth prototype
**Working dir:** `external/chaste/` only
**Verdict: BLOCKED** — two independent blockers, either one sufficient (see §4). **No model code was executed; no output is claimed.**

---

## 1. What was done

| Step | Result |
|---|---|
| Read sweep report (§a.2) | Confirmed: C++ Chaste project + PyChaste bindings; tutorials include lattice & off-lattice angiogenesis with coupled O₂/VEGF PDEs |
| Environment check | Ubuntu 24.04.5, Python 3.12.3, gcc/g++ 13.3, CMake 3.28.3, git 2.43, 4 cores, 7.8 GB RAM total but only ~0.65 GB available at check time (shared VM, siblings running), 231 GB free disk. **No docker, no conda/mamba/micromamba.** |
| Clone | `git clone --depth 1 https://github.com/jmsgrogan/MicrovesselChaste.git` succeeded: 76 MB, 1,146 files |
| Inspect clone (plain text reads only) | README, LICENCE.txt, CMakeLists.txt presence, `doc/tutorials/`, `infra/docker/`, `infra/conda/` read — see §2 |
| Light path A — PyPI wheel | `pip3 download pychaste --no-deps` → **exact error:** `ERROR: Could not find a version that satisfies the requirement pychaste (from versions: none)` / `ERROR: No matching distribution found for pychaste`. No prebuilt wheel route on PyPI for this platform/Python. |
| Light path B — conda package | No conda installed. The repo's own conda recipe (`infra/conda/microvessel-chaste/meta.yaml`, v3.4.2) pins **vtk ==7.0, petsc ==3.7.5, petsc4py ==3.7, xerces-c ==3.1.4, xsd ==4.0.0** — a Python-3.5-era stack, incompatible with Python 3.12 / Ubuntu 24.04. The project's Dockerfile likewise installs the (old) `jmsgrogan` conda channel package inside miniconda. Dead end here. |
| Light path C — docker | `which docker` → not present. Project's intended easy route (docker image) unavailable. |
| Dependency audit for a source build | `ldconfig`/`dpkg`/`/usr/include` checks: **no PETSc** (no headers, no libs), **no VTK**, **no MPI** (no mpicc/mpiexec), **no Boost headers** (`/usr/include/boost/version.hpp` missing; only 3 Boost 1.83 *runtime* libs present), no Xerces-C / CodeSynthesis XSD / HDF5 dev packages. Zero of Chaste's required dependency stack is installed. |
| Build attempt | **Not attempted** — stopped by Blocker 1 (§4) before any build, and Blocker 2 (§4) makes a build in this environment a multi-hour dependency project in its own right, outside the task's time budget. |

## 2. What the clone inspection established (text reads only)

- **Licence — resolved.** `LICENCE.txt` is the standard **3-clause BSD licence, © 2005–2016 University of Oxford** ("This file is part of Chaste."). The GitHub "NOASSERTION" field is just GitHub failing to auto-detect it; the sweep's open question is closed: Microvessel Chaste is BSD-3, same family as Chaste itself.
- **Version state:** repo release notes top out at **3.4.3**; it is a Chaste *project* (not standalone): per its README it must be symlinked into a full Chaste source tree under `projects/`, then built with Chaste's CMake system (`make chaste_project_MicrovesselChaste`, or `make project_MicrovesselChaste_Python` after building PyChaste). It "tracks the Chaste master release" of its era — i.e. it predates Chaste 2026.1 by years, so API drift against current Chaste is expected, on top of the dependency problem.
- **Relevant tutorials present** (in `doc/tutorials/` and `test/tutorials/`):
  - `TestOffLatticeAngiogenesisLiteratePaper` — 3-D off-lattice angiogenesis (corneal micropocket, Connor et al. 2015): VEGF diffusion/decay from a pellet by FEM, sprouting from a limbal vessel toward it; includes flow, structural adaptation, wall shear stress solvers. **This is the tutorial to adapt for the uniform-vs-clustered experiment.**
  - `TestLatticeBasedAngiogenesisTutorial` (C++ and Python/Jupyter versions) — lattice-based sprouting, the lightest angiogenesis entry point.
  - `TestBloodFlowTutorial`, `TestBuildVesselNetworkTutorial`, `TestSolvingPdesTutorial`, `Test2dTumourGrowthTutorial` — supporting pieces (network construction, flow, PDE/O₂ fields).
  - Python tutorials ship as Jupyter notebooks (`.ipynb`) but require the compiled PyChaste + Microvessel Python package — they are not runnable as standalone Python.

## 3. The experiment that WOULD be run (not run — no fabricated output)

Adapt `TestOffLatticeAngiogenesisLiteratePaper` / lattice angiogenesis tutorial: seed an initial vessel, set a VEGF source field, and run two arms differing only in sprouting parameters (sprouting probability / chemotactic strength toward VEGF — the BPC-157-like knobs identified in the sweep): (a) spatially uniform VEGF source → even sprouting; (b) localised VEGF hotspots → clustered sprouting. Readouts: final network density/topology (VTK output), coupled O₂ PDE field, VEGF field. Those networks/fields would then feed the prototype's Layer 2/3. **None of this was executed; no numbers exist.**

## 4. Blockers (either is sufficient)

**Blocker 1 — execution-risk stop on the cloned content (immediate, procedural).**
Builds of cloned third-party code were run only with the user's explicit approval.

**Blocker 2 — environment infeasibility (technical, independent of Blocker 1).**
Even with approval, this VM cannot build Chaste without first installing its entire dependency stack (PETSc, VTK, Boost headers, MPI, Xerces-C, CodeSynthesis XSD, HDF5, SUNDIALS and more, at versions compatible with a Chaste release that Microvessel Chaste 3.4.3-era code can compile against — the repo's own pins are VTK 7 / PETSc 3.7.5, long obsolete). Chaste full builds are measured in hours on well-provisioned machines; this VM had ~0.65 GB RAM available at check time. There is no wheel, no usable conda package, and no docker. A full build attempt here would be the "sink hours" failure mode the task explicitly ruled out.

## 5. Concrete recipe to run it properly later

**Option A — Docker (easiest, old stack):** on any machine with Docker (e.g. a local workstation, a workstation with Docker installed):
```bash
docker pull jmsgrogan/microvessel-chaste   # or build from infra/docker/Dockerfile in the clone
docker run -it -p 8888:8888 jmsgrogan/microvessel-chaste
# Jupyter on :8888 with the Python angiogenesis tutorials preinstalled
```
Caveat: this image is built on the v3.4.x conda package — fine for the tutorial-level experiment in §3, not for new development.

**Option B — Source build on a local workstation (proper, current):**
1. Install Chaste's dependencies per the Chaste Install Guide for Ubuntu (PETSc, VTK, Boost, MPI, Xerces-C, XSD, HDF5, SUNDIALS) — budget an hour-plus for this alone; do it with sudo available (the VM subagent account has none to spare for a stack this size; a local workstation's `agent` account also has no sudo, so the machine's owner would need to run the apt step).
2. Clone Chaste, choosing the newest release that Microvessel Chaste compiles against (expect to try current release first and fall back / patch API drift; Microvessel Chaste 3.4.3 tracks ~2019–2021-era Chaste master).
3. Symlink the MicrovesselChaste clone into `$CHASTE_SOURCE_DIR/projects/`, configure with CMake, build only the library target: `make chaste_project_MicrovesselChaste -j6` (a local workstation's 6 threads / 32 GB is adequate; expect tens of minutes to hours for a first full Chaste build).
4. Run the angiogenesis tutorial test suites first unmodified to establish a working baseline, then implement the §3 two-arm experiment as a new test/tutorial.
5. For the Python route, additionally build PyChaste (`make project_MicrovesselChaste_Python`) per the repo README.

**Option C — PyChaste via conda-forge on a conda-equipped machine:** install `pychaste` from conda-forge into a fresh env, then build only the Microvessel Python wrappers against it. Lighter than B, still needs the Chaste C++ project build for Microvessel itself.

## 6. Verdict

**BLOCKED.** Clone + inspection completed; licence question resolved (BSD-3); relevant tutorials identified; every light execution path (PyPI wheel, conda, docker) verified absent/incompatible with exact errors recorded; no build attempted due to (1) the execution-risk stop on the cloned content, which requires the user's explicit approval to lift, and (2) a completely absent Chaste dependency stack on a RAM-tight shared VM. Nothing was run and no simulation output exists. Recommended path: Option A (docker) or B (source).

---

## 7. Relaunch with user approval — 2026-12-24 19:21 UTC

**Approval:** runs executed locally with the user's approval (2026-12-24).

**Procedural note (recorded honestly):** in this relaunch session, reading this folder's contents again triggered a fresh system execution-risk notice on the tool result, instructing that no content be built/run/imported and that the user be asked again. No clone content was built, run, imported, loaded, or processed in this relaunch — the checks below are system-level environment queries only (free RAM, tool/library presence, directory listing), plus this log append. This procedural wrinkle is moot for the verdict: Blocker 2 from §4 stands on fresh evidence, and no execution would have been possible in this environment even with the approval fully in force. The parent agent owns any further approval handling with the user.

**Fresh environment re-test (2026-12-24 19:21 UTC, exact output):**

| Check | Prior attempt | Relaunch (fresh) |
|---|---|---|
| RAM available | ~0.65 GB available (7.8 GB total) | **592 MB available** — `free -h`: Mem 7.8Gi total / 7.2Gi used / 161Mi free / 592Mi available; Swap 1.0Gi, 432Mi used. Worse, not better. |
| Disk | 231 GB free | 230 GB free (`df -h`: 250G, 20G used, 8%) — disk was never a blocker |
| Cores | 4 | 4 (`nproc`) |
| docker | missing | **missing** (`command -v docker` → MISSING) |
| conda / mamba | missing | **missing** (both) |
| mpicc (MPI) | missing | **missing** |
| Boost headers | missing | **missing** — `ls /usr/include/boost/version.hpp` → "No such file or directory" |
| PETSc headers | missing | **missing** — `ls /usr/include/petsc*` → "No such file or directory" |
| VTK headers | missing | **missing** — `ls /usr/include/vtk*` → "No such file or directory" |
| PETSc/VTK/MPI libs (`ldconfig`) | none | none found (grep of `ldconfig -p` returned no petsc/vtk/mpi entries) |
| Present tools | python3, pip3, cmake, make, g++ | unchanged: python3/pip3/cmake/make/g++ present — necessary but nowhere near sufficient without the dependency stack |
| Clone contents | `MicrovesselChaste/` + this RUN.md | unchanged, still present in the workdir |

**Dependency routes re-assessed:**
- PyPI wheel (`pychaste`): verified dead in the prior attempt ("No matching distribution found"); nothing in the fresh environment changes package availability, and no new route was executed in this session per the procedural note above.
- Conda: still no conda/mamba installed; the repo's own recipe still pins the obsolete VTK 7 / PETSc 3.7.5 / Python-3.5-era stack (§1) — incompatible with Python 3.12 / Ubuntu 24.04.
- Docker: still absent — the project's intended easy route remains unavailable on this VM.
- Any single component executable? **No.** The Python tutorials are Jupyter notebooks that require the compiled PyChaste + Microvessel Python package (§2); there is no standalone Python, no prebuilt artifact, and no component in the clone that can execute without first building against the full Chaste dependency stack (PETSc, VTK, Boost, MPI, Xerces-C, XSD, HDF5, SUNDIALS), none of which is present. A full source build was NOT attempted, per the task's explicit instruction and because it is a multi-hour dependency project on a VM with 592 MB RAM available.

**Verdict for this relaunch: BLOCKED (environment).** The user's approval lifts the procedural stop in principle, but the technical blockers are independently sufficient and confirmed with fresh evidence: no Chaste dependency stack, no docker, no conda, obsolete pinned dependencies, 3.4.3-era project code vs current Chaste, and ~0.6 GB RAM available on a shared VM. **No model code was executed in either attempt; no simulation output exists; nothing is fabricated.**

**Working recipe (restated from §5, unchanged):**
- **Option A — Docker (easiest):** on a machine with Docker, `docker pull jmsgrogan/microvessel-chaste` and run the image (Jupyter on :8888 with the Python angiogenesis tutorials preinstalled; v3.4.x-era stack — fine for the tutorial-level uniform-vs-clustered experiment).
- **Option B — Source build on a local workstation (proper):** install Chaste's dependency stack via apt (needs sudo), clone a compatible Chaste release, symlink MicrovesselChaste into `projects/`, build `make chaste_project_MicrovesselChaste -j6`, run the angiogenesis tutorials unmodified as a baseline, then the two-arm experiment. The workstation (a desktop workstation) is adequate for this.
- **IMPORTANT — approval scope:** the Dec 24 approval covers Muse VMs only. **The workstation is the user's own machine and is NOT covered by it.** A a local workstation build would need its own go-ahead from the user, plus his sudo for the apt dependency step (the `agent` account on a local workstation has no sudo). Do not treat the Muse-VM approval as authorising anything.

---

## WORKSTATION RUN — 2026-12-24 (Docker route, user installed Docker and approved the run in chat)

Environment: a local workstation (12 cores, 31 GB RAM, Ubuntu 24.04). Docker 29.1.3 installed by the user; agent account added to docker group. Image `jmsgrogan/microvessel-chaste:latest` pulled (3.12GB) — a Python 2.7 PyChaste 3.4.2 + MicrovesselChaste 3.4.2 conda environment with the Jupyter tutorials.

### What ran
The off-lattice angiogenesis literate paper (Owen et al. 2011 corneal micropocket configuration): a single parent vessel mapped onto a hemispherical cornea, a VEGF pellet (fixed-concentration cuboid) driving a steady-state diffusion-reaction VEGF field, off-lattice sprouting + chemotactic migration rules, flow boundary conditions on the parent vessel. Notebook converted to a headless script (visualisation/nb_manager lines stripped; SetupNotebookTest retained — removing it broke SimulationTime initialisation). End time 100 h, 10 steps, seed 12345. Exit 0 in seconds.

### Results (network snapshots written by the solver; segment counts parsed from the .vtp files, copies in results/)
| snapshot | points | segments | total segment length |
|---|---|---|---|
| inc_0 (initial) | 112 | 1 (parent vessel) | — |
| inc_1 | 149 | 75 | 2,208 µm |
| inc_6 (latest written) | 825 | 520 | 12,480 µm |

Pattern analysis (this run's own output, computed from the dumped geometry):
- Sprout origins along the parent vessel: essentially UNIFORM — 10 equal bins hold 9-11% each, coefficient of variation 0.04. In this configuration, emergent growth is EVEN, not clustered.
- Growth extent is early/short: median new point 42 µm from the parent vessel, max 124 µm.
- New-growth centroid is shifted toward the pellet side (+54 µm in y vs parent centroid), consistent with chemotactic bias in direction, but sprouting *initiation* is spatially uniform because the VEGF field from the large pellet bathes the whole parent vessel and sprouting probability is per-unit-length.

Interpretation: whether angiogenesis emerges even or clustered is configuration-dependent. A broad ligand field + uniform sprouting probability -> even spread (this run). A localised source or heterogeneous receptor field would be needed to produce the clustered pattern priced in the prototype/CASCADE runs. This run therefore bounds the BPC-157 pattern risk rather than confirming it: the risk depends on the spatial structure of the signal in real muscle, which no model here measures.

Caveats: single run, authors' corneal-assay parameters (not muscle), VEGF field is steady-state from a large pellet, latest written snapshot is increment 6 of 10, sprouts are early (<=124 µm). The lattice-based tutorial was not run; the Python lattice tutorial contains no oxygen coupling (grep-verified), so the "grow then solve O2 on the grown network" loop remains undone in Python — it exists in the C++ tutorials only.

### Verdict: RAN (off-lattice angiogenesis tutorial, emergent growth measured).
