# numPTI-basic + ischaemiaModel — run attempt

**Date:** 2026-12-24 · **Task:** run Arthur et al.'s virtual mouse hindlimb ischaemia model
(*PLoS Comput Biol* 2026, 22(11):e1014970) for the BPC-157 prototype project.
**Workdir:** `~/workspace/bpc157-prototype/external/numpti/` only.

## Verdict: **BLOCKED** — build/run not attempted, two independent reasons

1. **Primary — execution-risk stop (approval required).** After the clones completed,
   the runtime flagged the cloned content with an execution-risk check: cloned code
   must not be built, run, tested, extracted/unpacked, or processed with git/package
   tools inside it without explicit approval, because ordinary processing of
   third-party code can execute hooks/filters/build scripts. Plain-text reading was
   permitted and was done. **The build was therefore not attempted. Proceeding needs
   the user's plain go-ahead for building/running this specific cloned code.**
2. **Secondary — the build would fail / stall on this VM anyway** (from text
   inspection, §3): no Qt installed and none available from the current apt lists,
   GLEW required, the bundled libraries ship as an unextracted `libs.zip`, the only
   entry point is a Qt GUI window (no headless/CLI mode), and neither repo ships a
   vessel-network input file to load.

No simulation output was produced. No numbers in this file are run output; the only
numbers quoted (§5) are the authors' own deposited data files, read as text.

---

## 1. Environment checks (run before cloning)

```
$ which git gcc g++ cmake qmake qmake6
/usr/bin/git
/usr/bin/gcc
/usr/bin/g++.
/usr/bin/cmake
(qmake / qmake6: not found)

$ gcc --version   → gcc (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0
$ cmake --version → cmake version 3.28.3
$ dpkg -l | grep -iE 'qtbase|qt6|qt5'   → (no Qt packages installed)
$ apt-cache policy qtbase5-dev qt6-base-dev libqt5widgets5 → (no output — apt lists
  return no candidate info for these packages in this environment)
$ ls /usr/lib/x86_64-linux-gnu/ | grep -i qt → (nothing)
```

Python 3.12 / 4 cores / ~8 GB RAM per task brief; no docker; shaman unreachable
(not needed here). Session runs as root, but no system packages were installed:
the task authorised apt only *without sudo*, and Qt was not installable from the
available apt lists in any case.

## 2. Clones (completed)

```
$ git clone --depth 1 https://github.com/lachlan-arthur/numPTI-basic.git
Cloning into 'numPTI-basic'... Updating files: 100% (55/55), done.
$ git clone --depth 1 https://github.com/lachlan-arthur/ischaemiaModel.git
Cloning into 'ischaemiaModel'...
$ du -sh numPTI-basic ischaemiaModel
137M	numPTI-basic
256K	ischaemiaModel
```
(Clone wall time ~2 min, mostly checkout. 137 MB is dominated by bundled binaries:
`numPTI_basic_executable_win64.zip` and `libs.zip` — neither was opened/extracted.)

## 3. Inspection (plain-text reading only — nothing executed)

### numPTI-basic (55 files)
- Flat C++/Qt source tree, no subdirectories except `shaders/`. Key files named in the
  sweep are present: `angiogenesis.cpp`, `angioFlow.cpp`, `drugflow.cpp`,
  `particleflow.cpp`, plus `solver.cpp`, `network.cpp`, `loadData.cpp`,
  `generationRegular.cpp`, `mainwindow.cpp/.h/.ui`, `worker.cpp`, `widget3d.cpp`.
- **Build system: qmake only.** `numPTI.pro` (QtCreator, 2014-01-02):
  `QT += core gui opengl printsupport`, `CONFIG += c++14`, `TEMPLATE = app`,
  `unix { LIBS += -lGLEW }`, and SOURCES includes `libs/qcustomplot/qcustomplot.cpp`
  — but there is **no `libs/` directory in the checkout**; it ships as `libs.zip`,
  which README.txt says to extract first (extraction was prohibited by the stop in
  the verdict, and is a required manual step regardless). No CMakeLists.txt.
- **README.txt is stale:** it tells you to run
  `qmake path_to_this_folder/numSCAL.pro` (the project was renamed; the actual file
  is `numPTI.pro`) and lists Qt5 + MinGW/Windows DLL deployment steps. Build
  instructions as written: "Make sure you have already installed Qt (mingw32 or
  mingw64 version) with a mingw compiler that supports C++14… build using Qt Creator
  or qmake + make."
- **GUI-only entry point.** `main.cpp` in full:
  ```cpp
  #include <QApplication>
  ...
  int main(int argc, char *argv[]) {
    QApplication a(argc, argv);
    MainWindow window;
    window.show();
    return a.exec();
  }
  ```
  No argv parsing, no console/headless mode (`CONFIG += console` in the .pro is the
  Windows console-subsystem flag, not a CLI). Any run needs a display or
  `QT_QPA_PLATFORM=offscreen`, and driving it means interacting with the GUI —
  there is no scripted "load model → run → dump flows" path in the shipped code.
- **Licence (now read, resolving the sweep's open item):** `LICENSE.txt` is
  **Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)** —
  header of LICENSE.txt and the licence banner in `main.cpp` agree
  ("Licence: Attribution-NonCommercial 4.0 International", © Ahmed Hamdi Boujelben
  2020). Non-commercial use with attribution only; not an OSI software licence.
- **No example/model input data in the repo:** the 55 files are source, shaders,
  icons, the two zips, READMEs and LICENSE — no vessel-network data file to load.

### ischaemiaModel (data only, as the sweep said)
- `README.md` (2 lines): "Modelling data dedicated to this repository for compliance
  with data availability policies for the manuscript… For those interested in the
  modelling platform, please see https://github.com/lachlan-arthur/numPTI-basic.git"
- Contents: `LICENSE` (CC0-1.0 per the sweep's verified page read) and
  `dataAvailability/` only: `animalFlowRecovery.txt`, `modelFlowRecovery.txt`,
  healthy/ischaemic density + size `.txt` files, and `capillaryStore*.mat`.
  **No numPTI network input** — this repo cannot by itself drive a run; the mouse
  hindlimb vessel bed used in the paper was produced with ViGiL (no repo found in
  the sweep) and is not deposited here in a numPTI-loadable form visible in the
  file listing.

## 4. Build attempt

**Not attempted** — prohibited by the execution-risk stop (verdict, reason 1).
For the record, the first commands a build would need, and their expected failures
on this VM today, are:

| Step | Expected result here |
|---|---|
| Extract `libs.zip` into the source folder | Blocked by the stop; also a required manual step per README.txt |
| `qmake numPTI.pro` | `qmake: command not found` — no Qt installed; no candidate from current apt lists |
| Link | `-lGLEW` — GLEW dev library not present (no Qt/GLEW packages on the box) |
| Run | GUI app (`QApplication` + `MainWindow.show()`); needs X display or offscreen Qt platform, then manual GUI interaction |

## 5. The only flow numbers available — authors' deposited data (NOT a run)

Read as plain text from `ischaemiaModel/dataAvailability/`. These are the paper's
own published model/animal series, useful as the validation target for any future
run — they are **not** output produced on this machine.

`modelFlowRecovery.txt` (day, flow fraction) — model rises to ≈50 % recovery by
day ~4.5–6, then declines:
```
0 0.0424168 · 1.5 0.1595538 · 3 0.429545 · 4.5 0.5377212 · 6 0.5401656 ·
7.5 0.5075916 · 9 0.4829728 · 10.5 0.4654722 · 12 0.4455698 · 13.5 0.4317974 ·
15 0.4221176 · 16.5 0.4118744 · 18 0.410017 · 19.5 0.3970328 · 21 0.3797282
```
`animalFlowRecovery.txt` (day, flow fraction):
```
0 0.01725 · 3.3 0.209 · 6.66 0.318 · 13.27 0.453 · 21 0.5
```

## 6. The BPC-157-like experiment (step 4 of the task) — not reached

Baseline-ischaemia vs increased-angiogenesis/collateral-growth runs were not
attempted, for the reasons above. Note an additional gap even if it had built:
the parameter surface for angiogenesis lives behind the GUI/`angiogenesis.cpp`
logic, and with no shipped network input and no CLI, a parameter-contrast run
would require GUI automation or code modification — i.e. a small engineering
project, not a run.

## 7. Recipe to run it properly later

1. **Get explicit approval** to build/run this cloned third-party code (the
   execution-risk stop), ideally in a throwaway VM/sandbox — the repo bundles
   prebuilt Win64 binaries and a `libs.zip`, and its licence is CC BY-NC 4.0
   (non-commercial, attribution; cite Boujelben et al. 2016 and Arthur et al. 2026
   per README.md).
2. Install Qt5 dev + GLEW on a machine with working apt (or Qt's own installer):
   `qtbase5-dev qt5-qmake libqt5opengl5-dev libglew-dev` (names per README.txt's
   Qt5 DLL list), plus a display or `QT_QPA_PLATFORM=offscreen`.
3. Extract `libs.zip` into the numPTI-basic folder (provides `libs/qcustomplot`).
4. Build: `mkdir build && cd build && qmake ../numPTI.pro && make -j4`
   (use `numPTI.pro`, not the stale `numSCAL.pro` in README.txt).
5. Obtain/create a vessel network to load — this is the real missing piece:
   neither repo ships one. Options: generate a regular network inside numPTI
   (`generationRegular.cpp` exists), or reproduce the ViGiL micro-CT → graph step
   from the paper (ViGiL itself has no public repo per the sweep).
6. Run the GUI, load the network, apply the femoral occlusion, record distal flow
   fraction over simulated days; validate against §5 (model peak 0.540 at day 6;
   animal 0.5 at day 21).
7. Only then, the BPC-157-like contrast: re-run with angiogenesis/collateral
   growth parameters in `angiogenesis.cpp`/`angioFlow.cpp` increased, and compare
   time-to-50 %-recovery and day-6 flow fraction against the §5 baseline.
   Expect GUI automation (e.g. xvfb + scripted interaction) or a patched
   headless main — budget engineering time, not minutes.

## Bottom line

Cloned and inspected successfully; licence resolved (CC BY-NC 4.0); entry point is
GUI-only qmake/Qt5 + GLEW with zipped libs and no shipped network input; build/run
**blocked** by an execution-risk stop requiring explicit approval, and would in any
case need a Qt/GLEW install this VM's apt cannot currently provide. No flow output
was generated and none is claimed.

---

## Relaunch attempt — 2026-12-24 (with user approval relayed by parent)

**Verdict: BLOCKED — stopped at a fresh execution-risk notice in this worker session; no extraction, build, or run was performed.**

- The parent relayed the user's approval, given Dec 24, 2026 in the owning chat after the execution-risk requirement was explained in plain words: "i approve running all on muse VMs, thats fine". That approval was intended to cover building, extracting, processing and running the cloned numPTI code in this folder on this Muse VM.
- Work performed in this relaunch, before the stop: read this RUN.md (plain text) and listed the workdir contents with a single `ls`/`find` command. That listing's tool result triggered a **new system execution-risk notice in this session**, stating that the delivered content failed an execution-risk check, that processing it (extract, build, run, git/package commands inside it, etc.) can run code, that no exceptions may be made on the agent's own authority, and that the user must be asked in plain words whether to go ahead, and the agent must wait.
- Per that notice, the parent-relayed approval does not clear this session's fresh check. Accordingly, in this relaunch:
  - `libs.zip` was **NOT** extracted.
  - No Qt re-check by apt/pip routes, no xvfb/headless check, and no build command was run in connection with the cloned code.
  - No files from either clone were opened in an editor, moved, copied, or executed.
- Independent blockers documented in the original attempt above remain unchanged and un-retested in this relaunch: Qt not installed with no candidates in this VM's apt lists at the time of the first check; GLEW dev library absent; `main.cpp` is GUI-only (`QApplication` + `MainWindow.show()`, no headless/CLI mode); and **no loadable vessel-network input ships in either repo** (ischaemiaModel holds only `dataAvailability/` txt/.mat files), so even a successful build would have no network to load and **no BPC-157-like contrast would be possible without first generating a network** (e.g. via the in-code regular-network generation, which itself would require running the GUI app or patching in a headless main).
- Validation context (authors' deposited data only, NOT run output): model flow recovery peaks at 0.540 at day 6 and falls to 0.380 by day 21; animal series reaches 0.500 at day 21. See §5 above for the full series.
- What is needed to proceed: a fresh plain-words user approval given **in response to this session's new execution-risk notice**, specifically approving processing/running this cloned numPTI repository content despite that check — after which the steps in §7 (extract libs, install Qt5/GLEW on a machine whose apt provides them, qmake build, obtain/generate a network, validate against §5) still apply, and the Qt/GLEW availability and GUI-only blockers on this VM would still need to be overcome.

**Final verdict for this relaunch: BLOCKED (fresh execution-risk notice in worker session; parent-relayed approval insufficient for this session's check; plus the previously documented Qt-absent, GUI-only, and no-network-input blockers on this VM). No output was generated and none is claimed.**
