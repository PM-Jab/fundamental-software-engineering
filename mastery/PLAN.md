# Mastery Courses — Go & Rust (Design Spec)

**Status:** Design settled 2026-12-10. S1 is the next slice; nothing is built yet.
**Build log:** [`BUILD-LOG.md`](./BUILD-LOG.md). It holds what was built and verified. This file holds the boundary, the decisions and the contracts.
**Audience:** the repo owner, a senior Go engineer. Their daily coding has moved to AI, and their own work has shifted to system design and incident investigation.

---

## 1. Purpose

These are two study tracks for the owner. They are separate from the sister's beginner course, which moves to `fundamental/`.

- **Go mastery.** Sharpen hands-on Go until the owner can defend an expert claim: *what Go is, what it is good for, and what each design choice costs.*
- **Rust mastery.** The same aim, taught *against Go*. Every unit answers: "what does Rust buy me over the Go I already know, and at what cost?" The track ends in a decision memo on migrating services from Go to Rust.

This is **not** a leetcode track. Each unit is an incident to investigate, not a puzzle.

---

## 2. Settled decisions (with reasons)

| # | Decision | Reason |
|---|---|---|
| D1 | Layout: `fundamental/` (sister's course), `mastery/go/`, `mastery/rust/`. The root `README.md` becomes a track index. | Short names that state the goal; a third language can be added later without restructuring. |
| D2 | The repo stays **public**. Only polished work (position papers, evidence) is meant to be shown. | The public record is the owner's portfolio of expertise. |
| D3 | Evidence of expertise: a **position paper per unit**, plus a **capstone talk** with a long-form write-up. | It is something presentable, and it forces "what it costs / when to choose otherwise". |
| D4 | Each unit is **incident-driven**: a broken or slow program, real tools, primary-source reading, a fix, then a paper. | Plays to the owner's incident-investigation strength. Explaining *why it broke* forces runtime-level understanding. |
| D5 | **AI never writes challenge solutions.** After the first attempt, AI acts only as a Socratic reviewer under [`REVIEWER.md`](./REVIEWER.md) (created in S2). | The goal is to rebuild hand-written instincts. |
| D6 | **Go first, then Rust.** About 4–5 h/week, one unit per week. | Go pays off at work right away. Rust is learned fastest as a contrast to deep Go knowledge. |
| D7 | Rust is "for Go engineers" and ends in a migration case study plus a **"should we migrate?" memo**. | Being able to qualify "Rust is fast" is the expert skill. |
| D8 | `fundamental/` is **moved only**; its content is not edited (except link fixes the move forces). | Separate audience, separate slice. |
| D9 | Go version: **latest stable at the time each unit is authored**, pinned in that unit's `go.mod`. The owner's machine is upgraded from 1.24.2. | Recent changes are expert material: container-aware GOMAXPROCS (1.25), `testing/synctest`, Green Tea GC. |
| D10 | **No reference solutions are committed.** Acceptance tests are the oracle. The build proves a fix exists with a scratch fix, records that in the log, and discards it. | A committed solution is one click away and ends the challenge. |
| D11 | Incidents are synthetic but **modelled on public postmortems**, cited in each unit. Each README has an optional "Your incident" slot. | Real citations make the talk credible. The owner's own cases must be anonymised, because the repo is public. |
| D12 | **Just-in-time authoring:** one unit per build slice, written while the owner studies the previous unit. | Later units can absorb what earlier ones reveal, and there is no up-front cost for 28 units. |
| D13 | A diagnostic in Unit 0 can **fast-track** a unit: the owner skips the guided reading but still does the incident's acceptance test and the position paper. The incident is never skipped. | Respects existing knowledge while still demanding proof. |
| D14 | Each runtime unit names **1–3 runtime/std source files or functions** to read, with guiding questions. The Rust track does the same with `std` and Tokio. | Reading the source is a mark of expertise you can demonstrate. The guiding questions keep it bounded. |
| D15 | Linux-only behaviour (cgroup CPU/memory limits, OOM-kill, network timeouts) runs in **`docker compose` with explicit limits**. Go-vs-Rust benchmarks use the same container setup. | On macOS these incidents do not happen, so they would be fake. Docker Desktop is installed. |
| D16 | Study workflow: a **`study/go-NN` / `study/rust-NN`** branch per unit. The owner fixes `incident/` in place (history keeps the original) and merges their own study PR into `develop`. | Keeps every attempt reviewable, and gives a green CI check as the finish line. |
| D17 | Capstones. **Go:** a 30–40 min talk with slides plus a long-form write-up built from the position papers. **Rust:** the migration memo plus a 10 min talk. | The talk is the "proudly present" moment; the write-up is what stays findable afterwards. |
| D18 | Recheck exception for this repo: separate post-merge rechecks for **S1 and S2 only**. From S3 on, each build session *starts* with a bounded check that the previous slice landed (see §7). It is recorded in the repository's root `AGENTS.md`. | Unit slices are self-contained content that proves itself through fail-then-pass acceptance. A whole recheck session per unit would cost more than it catches. |

---

## 3. Contracts every unit must meet

These are what a fresh build session must not break. S2 copies them into the repo's `AGENTS.md`.

### 3.1 Unit folder

```
mastery/<go|rust>/NN-slug/
  README.md      incident ticket · learning goals · required reading · source-reading tasks · "explain it" questions · optional "Your incident" slot
  incident/      runnable broken program + reproducer (script, load generator or compose file)
  acceptance/    tests/benchmarks: FAIL on incident/ as shipped, PASS once fixed
  notes.md       empty stub — the owner's investigation log
  position.md    copy of the position-paper template — the owner fills it in
```

- Every Go unit is its **own module** (its own `go.mod`, D9). Rust units are their own cargo package.
- Acceptance tests sit behind a build tag: Go `//go:build acceptance`, Rust a `acceptance` cargo feature. That way, ordinary CI builds and vets them without running them.
- A unit needing Linux limits ships `incident/compose.yaml` with explicit `cpus` / `mem_limit` values. Its acceptance test drives that compose file.

### 3.2 The acceptance proof (test-first)

This must hold before a unit merges, and is recorded in `BUILD-LOG.md`:

1. The acceptance tests **fail** against `incident/` as shipped, for the *intended* reason. Record the failure output in a log file.
2. A **scratch fix**, made in the session scratchpad and never committed, makes them **pass**.
3. The failure is **deterministic**, or flaky only within a stated bound (e.g. "fails ≥ 9/10 runs at `-count=10`"). Race and scheduler units must state their bound.

### 3.3 Content rules

- **Never** commit a solution, a `solution/` folder, or a hint that gives away the fix. The README describes the *symptom*, never the cause.
- Cite **at least one primary source** (Go spec, memory model, a design doc, a go.dev blog post, runtime source; for Rust: the Book, Reference, Nomicon, Async Book, std/Tokio source) **and at least one real-world postmortem or engineering write-up.** Check that each URL resolves before citing it.
- The "explain it" questions must be answerable only by someone who understood the mechanism. Avoid "what does X do" recall questions.
- Do not touch `fundamental/`.
- Everything is written in English.

### 3.4 Position-paper template (`mastery/POSITION-TEMPLATE.md`, created in S2)

About one page, with these sections: **Claim** (one sentence you'd defend in a design review) · **What it is** · **Good for** · **What it costs** (with numbers) · **Choose otherwise when** · **Evidence** (your benchmark, profile or trace, committed or linked) · **Sources**.

### 3.5 CI (`.github/workflows/mastery.yml`, created in S2)

- **Every PR and every push to `develop`:** for each unit module, run build, `go vet` and a `gofmt -l` check (Rust: `cargo check`, `clippy -D warnings`, `fmt --check`). Acceptance tests are **not** run here.
- **Branches `study/go-NN` / `study/rust-NN`:** also run *that unit's* acceptance tests, including any compose-based ones. A green check means the owner's fix really passes.
- The repo is public, so Actions minutes are free.

### 3.6 Progress table (`mastery/README.md`)

S2 creates **all rows up front**, for Go 0–13 and Rust 0–13. Columns: unit · status (`not built` / `ready` / `in progress` / `fast-tracked` / `done`) · date done · position-paper link. Build slices change only their own row's status to `ready`. The owner changes the rest. This avoids merge conflicts between a build PR and a study PR.

---

## 4. Course content

### 4.1 Go track

| # | Unit | Incident handed to the owner | Model · effort for the build |
|---|---|---|---|
| 0 | Diagnostic + toolbelt | A calibration quiz (see §4.3); set up pprof, `go tool trace`, `benchstat`, `-race`, `-gcflags=-m`, `GODEBUG` | Opus 5.5 · high (part of S2) |
| 1 | Slices, maps, strings internals | A batch job corrupts records through a shared backing array; a map's memory never shrinks after deletes | Sonnet 5.5 · high |
| 2 | Interfaces & method sets | A function returns a "nil" error that isn't nil; cost of dynamic dispatch vs devirtualization | Sonnet 5.5 · high |
| 3 | Escape analysis & allocation | A hot path allocating tens of MB/s; `sync.Pool` trade-offs and pitfalls | Opus 5.5 · high |
| 4 | GC tuning | A container is OOM-killed under its limit; `GOGC` vs `GOMEMLIMIT`; Green Tea GC | Opus 5.5 · high |
| 5 | Scheduler (GMP) | p99 latency spikes from CPU throttling (GOMAXPROCS vs cgroup quota); blocking syscalls | Opus 5.5 · **xhigh** |
| 6 | Goroutine lifecycle | A slow goroutine leak; designing `context` cancellation | Opus 5.5 · high |
| 7 | Memory model & data races | A flaky counter and torn reads; happens-before; `sync/atomic` | Opus 5.5 · **xhigh** |
| 8 | Concurrency patterns & backpressure | A pipeline deadlock; channels vs mutexes; `errgroup`; bounded worker pools | Opus 5.5 · high |
| 9 | Errors & package/API design | Callers can't tell failure kinds apart; wrapping, sentinel errors vs error types, when to panic; designing a package's public surface | Sonnet 5.5 · high |
| 10 | Generics & iterators | A generic rewrite slower than the interface version (GC-shape stenciling); range-over-func | Opus 5.5 · high |
| 11 | `net/http` in production | Connection-pool exhaustion, missing timeouts, slowloris | Opus 5.5 · high |
| 12 | Testing rigour | Flaky time-based tests (`testing/synctest`), fuzzing, honest benchmarks with `benchstat` | Sonnet 5.5 · high |
| 13 | Capstone | Scaffold for the talk and write-up only — the owner writes them | Sonnet 5.5 · medium |

**Candidate sources.** The build verifies each one and may substitute others:
- Unit 1: go.dev blog "Go Slices: usage and internals" and "Arrays, slices (and strings): The mechanics of 'append'"; "Faster Go maps with Swiss Tables"; golang/go#20135 (maps don't shrink).
- Unit 2: the Go FAQ entry "Why is my nil error value not equal to nil?".
- Unit 3: golang/go#23199 (`sync.Pool` retaining large buffers).
- Unit 4: "A Guide to the Go Garbage Collector" (go.dev/doc/gc-guide); Twitch's "Go memory ballast" post; the Green Tea GC blog post.
- Unit 5: Uber `automaxprocs`; go.dev blog "Container-aware GOMAXPROCS"; `runtime/proc.go` (`findRunnable`, `schedule`).
- Unit 6: `go.uber.org/goleak`; a Go goroutine-leak profiling experiment, *if present in the pinned version — verify*.
- Unit 7: go.dev/ref/mem; Russ Cox's "Hardware / Programming Language Memory Models".
- Unit 10: PlanetScale "Generics can make your Go code slower".
- Unit 11: Cloudflare "The complete guide to Go net/http timeouts"; `net/http/transport.go`.
- Unit 12: go.dev blog on `testing/synctest`; go.dev/doc/security/fuzz.

### 4.2 Rust track (taught against Go)

R0 starts once the owner reaches Go Unit 12. Rust is **not installed yet**; R0 installs it with `rustup`.

| # | Unit | Go contrast / incident | Model · effort |
|---|---|---|---|
| 0 | Toolbelt: cargo, clippy, criterion, flamegraph, miri | Install, extend CI, write the diagnostic quiz | Sonnet 5.5 · medium |
| 1 | Ownership & moves | GC vs deterministic drop: port Go Unit 4's OOM case | Opus 5.5 · high |
| 2 | Borrowing & lifetimes | Go Unit 1's aliasing bug becomes a compile error | Opus 5.5 · high |
| 3 | Enums, `Result`, pattern matching | Go Unit 9's error design | Opus 5.5 · high |
| 4 | Traits & generics | Monomorphization vs GC-shape; `dyn` vs `impl` (Go Units 2, 10) | Opus 5.5 · high |
| 5 | Smart pointers & interior mutability | `Rc`/`Arc`/`RefCell`/`Mutex` — what Go's GC hides | Opus 5.5 · high |
| 6 | Memory layout & zero-cost abstractions | An honest Rust vs Go benchmark (Go Unit 3) | Opus 5.5 · high |
| 7 | Fearless concurrency: `Send`/`Sync` | Go Unit 7's races become compile errors | Opus 5.5 · high |
| 8 | Async Rust & Tokio | Futures vs goroutines; a blocking call stalls the runtime (Go Unit 5) | Opus 5.5 · high |
| 9 | `unsafe` & FFI | The Nomicon; finding UB with miri | Opus 5.5 · **xhigh** |
| 10 | Production service: axum, tracing, errors | Go Unit 11 | Opus 5.5 · high |
| 11 | Performance: when Rust *isn't* faster | Go Unit 6 | Opus 5.5 · high |
| 12 | Migration case study | Port a Go service from this course; measure latency, RSS, build time, LOC and dev time in identical containers | Opus 5.5 · **xhigh** |
| 13 | Capstone: "should we migrate?" memo + 10 min talk | Scaffold only | Sonnet 5.5 · medium |

Candidate sources: Discord "Why Discord is switching from Go to Rust" (GC latency spikes); Cloudflare's Pingora write-up; *Rust Atomics and Locks* (Mara Bos); the Tokio tutorial on blocking. Verify each before citing.

### 4.3 Unit 0 diagnostic (Go; Rust R0 mirrors it)

- **Two questions per unit, 1–12** (24 total). Each needs a short written answer *without* looking anything up. Example style: "why can `append` in a callee change the caller's data, and when can't it?"
- The owner also rates their confidence in each answer from 1 to 5.
- The AI reviewer grades the answers under `REVIEWER.md`. **A unit is fast-track eligible only if both of its answers are judged correct *and* both confidence ratings are ≥ 4.** The result is recorded in the progress table (D13).
- The toolbelt half is hands-on. Profile and trace a tiny provided program; record one finding from each tool in `notes.md`.

### 4.4 `REVIEWER.md` rules (created in S2)

The reviewer asks before telling. It never writes or dictates the fix. It checks every claim in `position.md` against the committed evidence. It flags hand-waving such as "it's faster" without numbers, or "the GC handles it" without the mechanism. It asks at least one "choose otherwise when" challenge question. It ends with a verdict of *defensible / needs work*, with reasons. Recommended reviewer model: **Opus 5.5 · high**.

---

## 5. Slices

| Slice | One-sentence boundary | Model · effort | Recheck |
|---|---|---|---|
| **Design PR** | Add this spec and an empty build log to `develop`. | — (this session) | none (docs only) |
| **S1** | Move the sister's course into `fundamental/` with history kept, and add a root track index. | Sonnet 5.5 · medium | **separate session** — Sonnet 5.5 · medium |
| **S2** | Build the `mastery/` foundation (README + progress table, `REVIEWER.md`, position template, repo `AGENTS.md`, CI) plus Go Unit 0. | Opus 5.5 · high | **separate session** — Sonnet 5.5 · medium |
| **S3 … S15** | One Go unit per slice (1 → 13), written just in time. Two small units may share a slice. | per §4.1 | in-session start check (§7) |
| **R0 … R13** | Rust toolchain + Unit 0, then one Rust unit per slice. | per §4.2 | R0 in-session start check, because it changes CI: its handoff records `cargo` CI green on the PR. |

**Reassess trigger, for any unit slice:** if the incident won't fail as shipped after two attempts, or the scratch fix won't make it pass, raise the effort one level and note why in `BUILD-LOG.md`.

**Git (workspace rules):** branch from `develop`; one commit = one micro change; push; open a PR into `develop`. **The owner merges.** `develop` → `main` is also the owner's call.

### 5.1 S1 — Move to `fundamental/` (READY)

**Prerequisite:** the design PR is merged into `develop`.

**Scope:**
1. `git mv` these into `fundamental/`: `module-1-git/` … `module-5-capstone/`, `plan.md`, `README.md`. Use one commit for the move only.
2. Delete the stray empty folders `lessons/` (an empty copy of the module tree) and `software-development-essentials/cohesion-coupling/`. They are **untracked** and contain no files, so they are deleted on disk with no commit. Confirm `find <dir> -type f` is empty before deleting.
3. Add a new root `README.md` as a track index. It is a short section per track: `fundamental/` (the sister's 12-week Python + Go course) and `mastery/` (the owner's Go & Rust tracks, linking `mastery/PLAN.md` until S2 adds `mastery/README.md`). Separate commit.
4. Check every relative link in `fundamental/**/*.md` still resolves (a scripted check). The move should keep them valid because the whole tree moves together. Fix only what is broken, in a separate commit.

**Exclusions:** no content edits in `fundamental/` (D8), even known-stale items such as "Go 1.22+". No `mastery/` content beyond this spec.

**Verification:** `git log --follow` on one moved file shows its pre-move history. The link check passes, with its output kept in a log file. `go vet` on a moved `.go` exercise is not needed; these are stand-alone teaching files.

**Completion:** a PR into `develop` exists; `BUILD-LOG.md` has an S1 entry; the handoff names the **S1 recheck** as the next session.

### 5.2 S2 — `mastery/` foundation + Go Unit 0 (DESIGNED; prompt is written by the S1 recheck)

**Scope:** `mastery/README.md` (track intro + full progress table, §3.6) · `mastery/REVIEWER.md` (§4.4) · `mastery/POSITION-TEMPLATE.md` (§3.4) · repo-root `AGENTS.md` (the §3 contracts, the D5/D10 rules, a pointer to this spec) · `.github/workflows/mastery.yml` (§3.5) · `mastery/go/00-diagnostic/` (§4.3, meets §3.1–3.3) · root `README.md` link updated to `mastery/README.md`. Also record the owner's Go upgrade step in the Unit 0 README (D9).

**Verification:** CI is green on the PR. On a throwaway `study/go-00` push, the acceptance job runs and fails as expected. Delete that branch afterwards and record its run link in the log. Unit 0's toolbelt program builds and profiles.

### 5.3 Unit slice template (S3+, R1+)

**Scope:** one unit folder meeting §3.1–3.3, plus its progress row set to `ready`.
**Start:** the §7 start check.
**Verification:** the §3.2 proof recorded; CI green on the PR.
**Completion:** a PR into `develop`; a log entry; the **next unit's** build prompt appended to §8 of this spec.

---

## 6. Prerequisites and environment facts (as of 2026-12-10)

- The repo `PM-Jab/fundamental-software-engineering` is **public**. `develop` was created from `main` (`4393f2d`) on 2026-12-10.
- Local Go is 1.24.2, which is older than the latest stable; the owner upgrades it (D9). Rust is not installed. Docker Desktop 25.0.2 is installed.

---

## 7. In-session start check (S3 onward — replaces the separate recheck, D18)

Bounded to **≤ 5 requests**:

1. Confirm the previous slice's PR is merged and its head is reachable from `origin/develop` (`git merge-base --is-ancestor`).
2. Confirm CI on `develop` is green at that commit.
3. Confirm `fundamental/` has not changed since S1: `git diff <S1-merge>..origin/develop -- fundamental/` is empty.

Record the result in `BUILD-LOG.md`. **If any step fails, stop and report — do not build on top of it.**

---

## 8. Next-session prompts

### S1 build prompt

> **Recommended:** Sonnet 5.5 · medium effort. The work is a mechanical `git mv`, a link check and a short README, with no runtime or teaching content. **Reassess** (switch to Opus 5.5 · high) only if the link check shows widespread breakage that needs judgment about content.
>
> You are building **slice S1** of the mastery-courses design in `/Users/ar667468/Desktop/claude cowork/fundamental-software-engineering`.
>
> Read, and nothing else by default: `/Users/ar667468/Desktop/claude cowork/AGENTS.md`, then this file's **§2 (decisions D1, D8)**, **§5 (Slices, git rules)** and **§5.1 (S1)**.
>
> **Status:** the design PR (adding `mastery/PLAN.md` and `mastery/BUILD-LOG.md`) must be merged into `develop` before you start. Check that `mastery/PLAN.md` exists on `origin/develop`. If it doesn't, stop and tell the owner.
>
> **Do:** run `git fetch`; branch `s1/move-to-fundamental` from `origin/develop`; carry out §5.1 steps 1–4, one micro change per commit; push; open a PR into `develop` (if `gh pr create` returns 503, use `gh api repos/PM-Jab/fundamental-software-engineering/pulls`). Append an S1 entry to `mastery/BUILD-LOG.md` (what moved, the link-check result with its log path, the `git log --follow` evidence, anything skipped). Commit that separately.
>
> **Do not:** edit any content inside `fundamental/`; create `mastery/` files other than the log entry; merge anything.
>
> **Done when:** the PR is open; the log entry is committed; your handoff gives the PR URL and names the next session — the **S1 recheck** (Sonnet 5.5 · medium). That session reads §5.1 and the merged diff, confirms the move landed on `develop` with history intact and no content changes, and writes the **S2 build prompt** into §8.
