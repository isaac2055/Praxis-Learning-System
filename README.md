# Praxis Learning System

A self-directed graduate curriculum in **quantitative methods** and **social-personality psychology literature**, run as a structured program with pre-registered assessments, worked solutions, and a public grade log.

Two arms run permanently in parallel, roughly two hours a day.

| | **ARM S — Statistics** | **ARM A — Advanced Audits** |
|---|---|---|
| Purpose | Build the quantitative foundation, bottom-up | Re-process prior coursework **and** stay current with the literature |
| Session days | 1, 3, 5 | 2, 4, 6 |
| Per session | 2 hrs — concept → hand computation → R | 1 hr new/recent papers · 1 hr course refresh |
| Course length | 8 weeks | 8 weeks |

**One week = one module.** Three sessions, then a **day-7 quiz that is ungraded by design** — its job is diagnostic: it decides what the *next* week contains. Content is never written more than a week ahead.

---

## Year 1

| | Months 1–6 | Months 7–12 |
|---|---|---|
| **Arm S** | ⟡ *The Architecture of Inference*<br>S1 Variance & Sums of Squares · S2 ANOVA · S3 Regression | ⟡ *Beyond the Linear Model*<br>S4 Multivariate · S5 SEM · S6 MLM |
| **Arm A** | ⟡ *The Social Mind*<br>A1 Attitudes · A2 The Self · A3 Social Cognition | ⟡ *The Situated Mind*<br>A4 Culture · A5 JDM · A6 Emotion & Affect |

---

## How assessment works

| Instrument | Graded | Purpose |
|---|---|---|
| Placement exam | ✗ | Establishes the floor; writes the first module |
| Weekly quiz (day 7) | ✗ | Diagnostic; writes the next module |
| **Midterm** (wk 4) | ✓ 40% | Evaluative |
| **Final** (wk 8) | ✓ 60% | Evaluative |

Graded instruments are **pre-registered**: committed and tagged *before* being sat, so the assessment provably predates the attempt. See **[PROTOCOL.md](PROTOCOL.md)**.

Results: **[GRADE-LOG.md](GRADE-LOG.md)** · Awards: **[CERTIFICATES.md](CERTIFICATES.md)**

---

## Repository layout

```
S1-variance-sums-of-squares/
├── README.md          syllabus + module map
├── week-01/           session-1.md · session-2.md · session-3.md · quiz.md
├── assessments/       midterm.md · final.md (pre-registered) + responses
├── solutions/         worked solutions
└── R/                 scripts and exercises
```

---

## What this is, and isn't

This is **documented continuing education**, not an accredited credential. Assessments are self-administered and, except where a co-signature is noted, self-marked. What it offers instead of institutional authority is **transparency**: every assessment is timestamped before it is taken, every answer and mark is published, and the full history is auditable in the commit log.

## Licensing

- **Written material** (courses, explanations, assessments, solutions) — [CC BY-SA 4.0](LICENSE-CONTENT.md)
- **Code** (R scripts, utilities) — [MIT](LICENSE)

All explanations, exercises, and assessments here are original work. No third-party course materials, article PDFs, textbook excerpts, or institutional exam papers are reproduced in this repository.
