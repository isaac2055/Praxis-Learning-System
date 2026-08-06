# S1 · Variance, Sums of Squares & the Partition

**Arm S — Statistics** · Set ⟡ *The Architecture of Inference* · 8 weeks

The first course of a three-course foundation. It assumes nothing.

---

## Why this course starts at zero

A 44-item, 8-format placement exam was sat before writing any content. Result: **≈3/44**. Every computation, every "why", every line of R, and all sixteen multiple-choice items returned *"I don't know."* The only items scored were term→situation associations (*binary outcome → logistic regression*; *unbalanced design → Type III*).

The diagnosis that follows from that shape: **the index is accurate but the book underneath it is missing.** Labels are attached to the right situations; they are simply hollow. That is a *better* starting point than partial misconception — there is nothing to unlearn — but it means nothing can be compressed.

Four design rules follow, and they govern every session:

1. **Hand computation before R.** Reaching for `var()` first would only produce another hollow label.
2. **Mechanism before name.** The word arrives after the thing it names.
3. **Hang new machinery on labels already held** — *"you already know unbalanced → Type III; here is why."*
4. **Assessments are computation-heavy.** Prose can be produced without understanding; arithmetic cannot.

---

## Module map

| Week | Module | Core |
|---|---|---|
| **1** | Variance & Sums of Squares | deviations · why we square · the mean as balance point · degrees of freedom from scratch · SS as the universal currency |
| **2** | Covariance & Correlation | covariance · scale dependence · standardising to *r* · what *r*² means |
| **3** | The Partition | SS_total = SS_model + SS_residual · R² as a ratio of sums of squares |
| **4** | 🎯 **MIDTERM** | modules 1–3 · pre-registered |
| **5** | Describing Spread & Shape | variance under transformation · standardisation · z-scores · distributions |
| **6** | From Partition to Inference | sampling variability · standard error · what a test statistic *is* |
| **7** | Consolidation | the full partition, end to end, by hand and in R |
| **8** | 🎯 **FINAL** | comprehensive · pre-registered → Course Certificate |

*Modules 5–7 are provisional. Each day-7 quiz rewrites what follows it.*

**Exit criterion:** the partition is second nature — SS can be computed, split, and interpreted by hand, and the logic transfers directly to ANOVA (S2) and regression (S3).

---

## Session format

Each session is two hours:

| | |
|---|---|
| **Concept** ~40 min | written explanation, readable cold |
| **Hand computation** ~50 min | do the arithmetic before touching a console |
| **R** ~20 min | reproduce what you just computed, and see it match |
| **Cards** ~20 min | generate the session's testables |

## Contents

```
week-01/      session-1.md · session-2.md · session-3.md · quiz.md
assessments/  midterm.md · final.md (pre-registered) + responses
solutions/    worked solutions
R/            scripts
```

---

[← Program README](../README.md) · [Protocol](../PROTOCOL.md) · [Grade Log](../GRADE-LOG.md)
