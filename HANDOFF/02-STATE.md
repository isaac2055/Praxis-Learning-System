# Current State — verified 2026-09-24

> [!important] Update 2026-11-13: restart decided and calendar re-dated
> - **Day 1 = Mon 2026-11-16.** **Arm S (statistics) only**, 3 sessions/week (Mon/Wed/Fri) plus a Sunday quiz (`quizS` mode). **Arm A is paused**, so the stale-sweep problem in item 2 below is deferred until Arm A resumes.
> - Why: the original 2 hrs/day × 6 days never started next to a heavy research load (S6 in the field, Ribbon launch, EPA, thesis proposal due by year end). Statistics is the real gap and serves his own analyses directly.
> - Work App `RAW` now has 8 rows (S1 Weeks 1–2: 2026-11-16 → 11-29). The header shows "Session n of N" and counts down to Day 1. Append Week 3+ rows only after each Sunday quiz.
> - The quiz day includes a **weekly public post** (what the quiz caught, how AI helped or hindered). This is the start of teaching learning-with-AI publicly under Praxis Brain.
> - Not deployed to Netlify. The live app at theworkcomps.netlify.app still runs the old calendar until Isaac deploys.
> - Item 1 below is resolved by this update; item 2 is deferred.

Everything here was checked against disk today. Where older notes disagree, **this file wins** — several paths changed recently.

---

## ⚠️ Paths moved

The Obsidian vaults were relocated from `~/Documents/` to **`~/Vaults/`** at some point after 2026-08-06. Any note, memory, or instruction referencing `~/Documents/Research Brain` is stale.

| What | Path |
|---|---|
| **This repo** (local) | `/Users/computer/Documents/Praxis Learning System` ← *still in Documents* |
| **This repo** (remote, public) | https://github.com/isaac2055/Praxis-Learning-System |
| Research Brain vault | `/Users/computer/Vaults/Research Brain` |
| Empirical Brain vault | `/Users/computer/Vaults/Empirical Brain` |
| Curriculum notes (vault side) | `/Users/computer/Vaults/Research Brain/Learning/Curriculum/` |
| **A1 source material** | `/Users/computer/Vaults/Research Brain/Learning/Courses (Material to Integrate)/Integrated!/Attitudes` |
| Other auditable courses | same folder: `Assessment`, `Culture`, `Methods`, `Social Cognition`, `The Self`, `MLM`, `Multivariate`, `SEM` |
| Work App | `~/Desktop/comps-unified/A-integrated/public/index.html` |

Vaults are exposed as MCP servers (`research-brain`, `empirical-brain`, `claude-brain`). Also available: `zotero`, `anki`, `perplexity-server`.

---

## Git state

Last commit **37d1be6** (2026-08-06), clean tree, remote `origin` set, repo **public**.
**No commits in 49 days** — consistent with the program never having started.

---

## What is built

| Area | Files |
|---|---|
| **Root spec** | `README.md` (incl. "Why this exists"), `TAXONOMY.md`, `PROTOCOL.md`, `NOTATION.md`, `GRADE-LOG.md`, `CERTIFICATES.md`, `LICENSE` (MIT, code), `LICENSE-CONTENT.md` (CC BY-SA 4.0, writing), `.gitignore` |
| **S1 — Variance, Sums of Squares & the Partition** | `README.md`; `assessments/placement-exam.md` + `placement-exam-response.md`; **week-01** (3 sessions + quiz); **week-02** (3 sessions + quiz) |
| **A1 — Attitudes & Persuasion** | `README.md` (incl. the 11→6 module compression + cull log); `sweeps/sweep-2026-08-06.md`; **week-01** (3 sessions + quiz) |
| **Tooling** | `tools/openalex_sweep.R` — verified working; `Rscript`, `httr`, `jsonlite` all present on this machine |

## What is NOT built

- S1 weeks **3–7**, midterm, final
- A1 weeks **2–7**, midterm, final (no `A1-attitudes/assessments/` directory yet)
- Any Anki decks for the curriculum (cards are *specified* at the end of each session but not created)
- No graded rows in `GRADE-LOG.md`. The only logged entry is the ungraded placement exam.

**This is correct, not incomplete.** Weeks 3+ are deliberately unwritten because each week is generated from the previous week's quiz.

---

## Two things are stale and need fixing before starting

### 1 · Work App calendar — 48 days out of date
`RAW` begins **2026-08-07**. It covers 14 days: `armS` on days 1/3/5, `armA` on 2/4/6, `quiz` on days 7 and 14. Three `blocksFor` mode branches were added (`armS`/`armA`/`quiz`) and `enrich()` was neutralized (a dead `enrich_legacy` remains but is never called). JS syntax was verified. Backup at `/tmp/index.beforePLS.html` — **likely gone after reboots; do not rely on it.**

→ **Agree a new Day 1 and rewrite the dates in `RAW`.**
→ **Never deployed to Netlify.** The learner said he would push it himself; confirm before assuming it is live.

### 2 · The sweep — 49 days stale
`sweep-2026-08-06.md` holds 36 articles (9 culled, 15 open access) from JPSP + PSPB since 2026-06-01. A1 Week 1's Hour 1 is built on four of them:

- **Kurdi, Melnikoff & Morris (2026, JPSP)** — the Level B paper, read at full depth
- Alper et al. (2026, PSPB) · Czarnek et al. (2026, PSPB) · Needy et al. (2026, PSPB)

Those are now ~2–4 months old. Either re-run the sweep and refresh Hour 1, or keep them and reframe as "recent" rather than "current." **The Kurdi paper is worth keeping regardless** — its design logic is the pedagogical point of A1 Week 1 Session 3, and it maps onto the 2007 debate unusually well.

---

## Where the learner is, academically

Passed comprehensive exams **2026-07-24, unanimous 3/3**. One unanimous Fail on a single Part B item (a recurring "name the SESP award roster" *format* that the prep had coded as a topic, not a format). Research area: attitudes, persuasion, reactance, self-affirmation, defensive processing; measurement work on Osgood's Evaluation–Potency–Activity dimensions. Goal is post-doc readiness by 2028.

Relevant to A1: **Osgood's EPA is the direct ancestor of the affective circumplex** (Evaluation→valence, Activity→arousal, Potency→dominance = Mehrabian & Russell's PAD). His own measurement work sits inside the literature A1 and the later A6 course cover.
