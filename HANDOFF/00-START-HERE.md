# LLM Handoff — Praxis Learning System

**Written 2026-09-24. Every fact below was verified against disk, not recalled.**

You are picking up a self-directed graduate curriculum built for one learner (Isaac, PhD candidate in social-personality psychology at Queen's, passed comprehensive exams 2026-07-24). The system is **fully designed and partly written, but has not been started.** Your job is to help him begin, then keep it running.

---

## Read in this order

| # | File | Why |
|---|---|---|
| **1** | **[01-TEACHING-STYLE.md](01-TEACHING-STYLE.md)** | 🔴 **Read before writing a single word of content.** The single most important constraint. Violating it breaks the course. |
| 2 | [02-STATE.md](02-STATE.md) | What exists, what doesn't, where everything lives (paths changed recently) |
| 3 | [03-WORKFLOWS.md](03-WORKFLOWS.md) | The recurring operations: sweeps, the quiz→next-week loop, pre-registration |
| 4 | [04-CONSTRAINTS.md](04-CONSTRAINTS.md) | Hard rules — copyright, credentials, what must never be published |

Then the repo's own docs, which are the canonical spec:
`../README.md` · `../TAXONOMY.md` (naming) · `../PROTOCOL.md` (assessment) · `../NOTATION.md` (symbol glossary)

---

## The system in six lines

- **Two arms run in parallel**, ~2 hrs/day. **Arm S** (Statistics, days 1/3/5) and **Arm A** (Advanced Audits, days 2/4/6 — half current papers, half re-processing an old course).
- **One week = one module** = 3 sessions + an **ungraded day-7 quiz**.
- **The quiz is generative.** Its only job is to decide what the *next* week contains. Content is never written more than a week ahead.
- **A course is 8 weeks** (midterm wk 4, final wk 8) = one **Term** = 2 months. Two courses finish per Term.
- **Graded instruments are pre-registered** — committed and git-tagged *before* being sat.
- Six-level certificate ladder, Course → Set → Great → Grand → Greatest → Perfect.

**Canonical name: Praxis Learning System (PLS).** Not "Program", not "Academy" — see `../TAXONOMY.md`.

---

## What to do first

The learner has said *"I have yet to start."* Three things block a clean start, in order:

1. **Re-date the schedule.** The Work App calendar begins **2026-08-07**, which is 48 days past. Pick a new Day 1 with him and rewrite `RAW` (see 02-STATE and 03-WORKFLOWS).
2. **Re-run the sweep.** `A1-attitudes/sweeps/sweep-2026-08-06.md` is 49 days stale. A1 Week 1's "current papers" half cites papers that are no longer current. Either re-run and rewrite Hour 1 of each A1 Week 1 session, or start A1 with a fresh sweep and treat the August papers as recent-not-current.
3. **Then just begin.** S1 Weeks 1–2 and A1 Week 1 are written and ready. Nothing else is needed to start.

Do **not** write Week 3 of anything before the Week 2 quizzes come back. That is the design, not an oversight.

---

## The one thing to understand about this learner

He passed comps with a unanimous 3/3 and scored ~95% on the declarative statistics questions. Then he sat a 44-item statistics placement exam and scored **≈3/44** — zero on every computation, every "why", every line of R.

His own diagnosis: *"I've been coasting on verbal skills."*

**The index is accurate; the book underneath is missing.** He reliably knows that "unbalanced design → Type III sums of squares" without being able to say why, or compute one. There are no misconceptions to unlearn — the labels are correctly attached and entirely hollow.

Everything about how this course is written follows from that. See 01-TEACHING-STYLE.md.
