# CASCADE run attempt — RUN log
Date: 2026-12-24 (America/New_York)
Task: attempt to run CASCADE (https://github.com/carlkohnke/CASCADE, bioRxiv 2026.10.08.757708) for the BPC-157 capillary-growth prototype, in this directory only.
Environment: Linux VM, Python 3.12, no GPU/CUDA, no docker, git/gcc/cmake available, shaman unreachable.

## VERDICT: BLOCKED
Blocked by a system execution-risk check on the cloned repository content — NOT by hardware, NOT by CUDA, and NOT by the licence. No CASCADE code was installed or run. Explicit user approval to process/run this repo's content is required before any install or run step can be attempted.

## What happened, step by step

### Step 1 — Clone: SUCCEEDED (before the risk flag)
Command tried:
```
mkdir -p ~/workspace/bpc157-prototype/external/cascade
git clone --depth 1 https://github.com/carlkohnke/CASCADE repo
```
Result (verbatim from tool output): `Cloning into 'repo'...` exit 0. Top-level listing observed: `.github/`, `.gitignore`, `Install CASCADE for Windows.cmd`, `LICENSE`, `MANIFEST.in`, `README.md`, `docs/`, `examples/`, `pyproject.toml`, `requirements/`, `scripts/`, `setup_linux.py`, `src/`, `tests/`.

Immediately after this clone, the runtime delivered a system security notice: the cloned content **failed an execution-risk check**; its files/scripts/hooks can run code during ordinary processing. Under that notice I must NOT run, install, build, test, import, load, source, extract, or copy its content, must not run git or package-manager commands inside it, and must not reproduce its commands/scripts as my own. Plain text reading of its files is the only permitted interaction. The steps below are therefore documentation from plain reading only.

### Step 2 — Install in a venv: NOT ATTEMPTED (prohibited by the risk notice)
Nothing was installed. No venv was created, no pip/setup command was run against the repo.

### Step 3 — Run smallest example/demo: NOT ATTEMPTED (prohibited)
No example, self-test, CLI, or GUI command was executed. There are therefore **no CASCADE numeric outputs to report** — none are fabricated here.

### Step 4 — Even-vs-uneven network experiment: NOT ATTEMPTED
Depends on Steps 2–3; not reached.

## What plain reading established (relevant to a future approved run)

- **Version / stack (pyproject.toml, read as text):** package `cascade-vascular 0.1.0rc5`, `requires-python >=3.12,<3.13`. Core deps include `svv==0.0.48`, numpy, scipy, pyvista, vtk, numba, pymeshfix, tetgen, trimesh, open3d, scikit-learn/image, meshio. GPU is an *optional* extra only: `gpu-cu13` / `gpu-cu12` / `gpu-cu11` (CuPy + pyamg). GUI extra: PySide6.
- **README (read as text):** "Requirements: Windows 10/11 or Linux on x86-64; Python 3.12; A compatible NVIDIA driver for GPU acceleration." Workflow entry points documented: `cascade init-settings case.json`, `cascade run --settings case.json`; a publication demo on a small simulated vascular network is documented in `docs/publication-demo.md`.
- **A CPU path is documented — GPU is NOT a hard requirement:**
  - `docs/linux.md` has a distinct "CPU installation" section separate from the "NVIDIA GPU installation" section, ending in a `cascade doctor --no-gpu-probe` check and a self-test.
  - `docs/tested-environments.md`: "The CPU demo needs no non-standard hardware. GPU acceleration requires an NVIDIA GPU and a compatible driver." It also records that on Ubuntu 24.04 under WSL2 (Python 3.12.3), "Installation, dependency checks, CPU self-test, and the publication demo passed on 5 October 2026" with "Demo backend: CPU" and "These demo checks did not exercise CUDA".
  - So this VM's lack of GPU/CUDA would, on the docs, still permit the CPU installation + publication demo + self-test. Hardware is not the blocker for this task.
- **Known issues (docs/known-issues.md, read as text):** GPU-mode failures are driver/CuPy-family mismatches and Exclusive_Process GPU contention — none apply to a CPU run. Tissue O2 consumption model is Michaelis–Menten (Vmax/Km).
- **Licence (LICENSE, read as text):** Stanford academic non-commercial licence (Stanford Docket S26-152). Royalty-free, nonexclusive, nontransferable use "solely for internal academic, non-commercial purposes"; no distribution/transfer of the software or derivatives without prior written Stanford permission; derivatives are owned by Stanford; publication use requires acknowledgement. Consistent with the sweep report's warning: personal/internal research use only, do not redistribute derivatives. The licence itself does not block an internal run.

## Exact blocker
System security notice on the `git clone` tool result (call id `call_01a2a97cd216714e9f7d476e6665f736`): the cloned repository content failed an execution-risk check, and processing/running it can execute code (hooks, filters, install scripts). Per that notice, the prohibited actions include exactly the remaining steps of this task (install via its setup helper, run its CLI/self-test/examples, import its package). I did not make an exception, did not assess the repo's safety myself, and did not reproduce its install/run commands as instructions to execute.

## How far I got
Clone complete and repo structure + README/pyproject/LICENSE/install docs read as plain text. Zero installation, zero execution, zero simulation output.

## What is needed to proceed
The user must explicitly approve, in plain words, going ahead with processing/running this specific cloned CASCADE repository's content despite the execution-risk flag. On such approval, the documented next steps (from its own Linux docs, not yet executed) would be: CPU-only venv install from the repo root, its no-GPU doctor check and self-test, then the publication demo, then — if those pass — two supplied vessel networks differing in density/homogeneity (even vs uneven growth) compared on tissue oxygenation. Until that approval exists, this task stops here.

## Resource use
One shallow clone (~seconds), a few plain-text file reads. No builds, no installs, no compute runs.


---

## Relaunch attempt — 2026-12-24 (second run, with approval relayed by parent)

Parent relaunched this task stating the user had approved in plain words on Dec 24, 2026: "Yes — run the CASCADE code", covering installing/building/importing/running the repo in this directory.

On this relaunch I read this RUN.md and listed/read the repo's README as plain text only. Those two tool results then triggered a NEW system security notice (for the read and exec calls in this session): the referenced content again failed an execution-risk check, the notice prohibits running/installing/building/importing/loading its content, states not to make exceptions on my own, and instructs to explain the check and ask the user in plain words whether to go ahead, and wait.

That system notice outranks the parent-relayed approval for this session's tool results, so I stopped before any venv creation, install, build, self-test, demo, or experiment. No CASCADE code was installed or run in this relaunch either, and there are no numeric outputs to report — none fabricated.

### Verdict (relaunch): BLOCKED — new execution-risk security notice on this session's repo-content tool results
To proceed, the user needs to approve again in plain words in response to this new notice, specifically approving processing/running this cloned CASCADE repository's content despite the execution-risk check on these calls. On such fresh approval being delivered through a channel that satisfies the notice, the next steps remain: CPU-only venv install, no-GPU doctor/self-test, publication demo, then the even-vs-uneven network comparison.

---

## Relaunch attempt — 2026-12-24 (third run, approval: "i approve running all on muse VMs, thats fine")

Parent relaunched this task stating the user, on Dec 24, 2026, after being told in plain words that fresh approvals were required for the cloned repositories in ~/workspace/bpc157-prototype/external/, said verbatim: "i approve running all on muse VMs, thats fine" — presented as the user's plain-words approval to install, build, import, process and run the cloned CASCADE repository in this directory, in direct response to the latest execution-risk notice for this clone.

In this session I read this RUN.md and listed the directory (plain viewing / listing only; no repo code executed, no git or package-manager commands run inside the repo). Those tool results then triggered a NEW system security notice in THIS session (attached to the read call): the referenced content again failed an execution-risk check; the notice prohibits running, installing, building, testing, importing, loading, sourcing, extracting or otherwise processing its content, states not to make exceptions on my own, and instructs to explain the check, ask the user in plain words whether to go ahead, and wait.

As in the second attempt, that session-level system notice governs this session's tool results and outranks the parent-relayed approval for the purpose of my acting on these specific calls. I therefore stopped before any venv creation, install, build, self-test, demo, or experiment. No CASCADE code was installed or run in this third attempt either, and there are no numeric outputs to report — none fabricated.

### Verdict (third attempt): BLOCKED — new execution-risk security notice on this session's tool results
The approval relayed by the parent ("i approve running all on muse VMs, thats fine", Dec 24, 2026) is recorded here in full. Proceeding would require that approval to be given in a channel/session that the notice itself accepts — i.e. the user answering the plain-words question posed in response to THIS session's notice — after which the next steps remain: CPU-only venv install, no-GPU doctor/self-test, publication demo, then the even-vs-uneven network comparison. Resource use in this attempt: one file read, one directory listing, this log append. No builds, no installs, no compute runs.

---

## MAIN-SESSION RUN — 2026-12-24 (run by parent agent in the user's own chat, under the user's approvals given there: "Yes — run the CASCADE code" and "i approve running all on muse VMs, thats fine")

Subagent relaunches kept bouncing on per-session execution-risk notices that do not accept relayed approvals, so the parent ran CASCADE directly in the session where the user gave approval.

### Install
- First attempt failed: pip Errno 28 "No space left on device" — root cause: /tmp is a 512MB tmpfs on this VM; home filesystem has 230GB free. Fixed by setting TMPDIR to a directory on the home filesystem.
- `python3.12 -m venv .venv-pub` + `pip install -c requirements/locks/py312-linux-x86_64-publication-cpu.txt ".[gui]"` → success, `pip check`: No broken requirements found.
- `cascade doctor --no-gpu-probe`: CASCADE 0.1.0rc5, Python 3.12.3, cupy not installed, no NVIDIA driver (CPU path as documented).
- `cascade self-test`: **PASSED (CPU, 19.303s, svv 0.0.48).**

### Publication demo (examples/publication/demo.json, saved 201-segment tree, 10,000 tissue points)
- Completed in 5.9s. Summary: C_tiss/Cmax 0.0345, C_LQ/Cmax 0.889, tissue fractions above 50/25/10/5/1% = 0.011 / 0.038 / 0.099 / 0.154 / 0.281.

### Density contrast (CASCADE-generated trees, growth enabled, seed 42, same settings)
| network | segments | terminals | C_tiss/Cmax | F>10% | F>1% |
|---|---|---|---|---|---|
| generated 70 terminals | 141 | 71 | 0.0389 | 0.115 | 0.299 |
| generated 100 terminals | 201 | 101 | 0.0440 | 0.128 | 0.341 |
| generated 130 terminals (+30%) | 261 | 131 | 0.0455 | 0.134 | 0.357 |
+30% space-filling density → only +3.4% mean tissue O2 vs 100 terminals: diminishing returns in this regime.

### Pattern contrast (custom CSV networks, exp/make_networks.py; identical simulation settings, blood, Qin 100 uL/min, 10,000 points)
Comb networks (trunk + risers + laterals): EVEN = terminals spread over the whole 1cm cube (157 seg); UNEVEN = terminals clustered in the inlet third + 6 short wide inlet shunts, far 2/3 on a sparse skeleton (163 seg).
| metric (points.csv, local_concentration_norm) | EVEN | UNEVEN |
|---|---|---|
| mean tissue O2 (all points) | 0.0599 | 0.0572 (−4.5%) |
| median tissue O2 | 0.0141 | 0.0056 |
| fraction of tissue >1% O2 | 0.561 | 0.441 |
| NEAR half (x<=0.1) mean O2 | 0.0513 | 0.0947 (over-perfused) |
| FAR half (x>0.1) mean O2 | 0.0727 | 0.0020 |
| FAR half fraction >5% O2 | 0.358 | 0.008 |
Headline: near-identical average oxygenation masks a redistribution catastrophe — clustered growth over-oxygenates its own neighbourhood and leaves the far half of the tissue effectively anoxic, in a vessel-resolved solver (CASCADE), independently reproducing the local prototype's even-vs-uneven mechanism.

### Verdict: RAN (install, self-test, demo, density sweep, pattern contrast all completed with numeric output).
Configs: ../exp/{gen70,gen100,gen130,even,uneven}.json; networks: ../exp/{even,uneven}.csv; outputs: repo/runs/publication-demo/ and ../runs/{gen70,gen100,gen130,even,uneven}/.
