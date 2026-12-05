# S1 · Week 1 · Session 3
## Splitting a sum of squares into parts

**2 hours** — Concept (40) → Hand computation (50) → R (20) → Cards (20)

> This is the session the whole course was aiming at. Everything so far — deviations, squaring, sums of squares — was preparation for one move: **taking a sum of squares apart.**
> Once you can do that, ANOVA and regression are not new techniques. They are this move, applied.

---

## 1 · Concept

### A new situation: the scores come in groups

Until now the numbers were one undifferentiated pile. Now suppose they arrive in two groups — say, a control group and a treatment group.

| | scores | group average |
|---|---|---|
| **Group A** | 3, 5, 7 | 5 |
| **Group B** | 6, 8, 10 | 8 |

All six together average **6.5**. Call that the **grand average** — the average ignoring which group anyone was in.

Now the question every experiment ever run is really asking:

> **Are these scores spread out because the groups differ, or just because scores vary anyway?**

Look at the data. Group B's scores are higher than Group A's — that's real spread *between* the groups. But scores also vary *inside* each group: 3, 5, and 7 differ from each other despite being in the same condition, and nothing about the grouping explains that.

Those are two genuinely different sources of spread, and we can measure each separately.

### The insight: every deviation splits in two

Take one score — say the 10 in Group B — and ask how far it sits from the grand average:

**10 − 6.5 = 3.5**

Now notice you can walk that distance in two steps instead of one:

| Step | Calculation | Distance |
|---|---|---|
| From the grand average to **Group B's average** | 8 − 6.5 | **1.5** |
| From Group B's average to **the score itself** | 10 − 8 | **2.0** |
| | **total** | **3.5** ✓ |

The same 3.5, split into a part explained by *which group you're in* and a part that is *variation within the group*.

That works for every score, always:

> **(score − grand average) = (group average − grand average) + (score − group average)**

The first piece is about **groups**. The second is about **everything else**.

### And the split survives squaring

Here is the fact that makes statistics possible. If you square each piece and add them all up, the two parts stay separate:

> **SS total = SS between + SS within**

- **SS between** — take each group's average, measure its distance from the grand average, square it, and multiply by how many scores are in that group. This is the spread *explained by grouping*. The multiplication is there because that one distance belongs to every score in the group, not just to its average: all three of Group B's scores sit in a group whose average is 1.5 above the grand average, so 1.5² is counted three times, once per score. It is a sum over scores like the other two, written the short way.
- **SS within** — inside each group, measure each score's distance from its **own** group's average, square, and add. This is the spread *left over*.

This is not obvious and it is not an approximation — it is exact, every time. (Squaring a sum of two things normally leaves a third, mixed quantity behind on top of the two squares. Here that mixed quantity works out to exactly zero, and it does so because of the zero-sum fact from Session 1: the within-group distances add to zero inside every group.)

**That identity is the engine of the rest of this course.** ANOVA divides those two pieces by their degrees of freedom and compares them. Regression does the same split with a line instead of groups, and calls the pieces "model" and "residual." In both, the headline figure is one piece over the total — the thing named two paragraphs below. Every one of them is this split.

### Doing it with our numbers

**SS total** — every score against the grand average of 6.5:

(3−6.5)² + (5−6.5)² + (7−6.5)² + (6−6.5)² + (8−6.5)² + (10−6.5)²
= 12.25 + 2.25 + 0.25 + 0.25 + 2.25 + 12.25 = **29.5**

**SS within** — each score against its *own* group's average:

- Group A (average 5): (3−5)² + (5−5)² + (7−5)² = 4 + 0 + 4 = 8
- Group B (average 8): (6−8)² + (8−8)² + (10−8)² = 4 + 0 + 4 = 8
- Total = **16**

**SS between** — each group's average against the grand average, weighted by group size:

3 × (5−6.5)² + 3 × (8−6.5)² = 3(2.25) + 3(2.25) = 6.75 + 6.75 = **13.5**

**Check:** 13.5 + 16 = **29.5** ✓

### Reading the result

Of the total spread of 29.5, about **13.5 is attributable to the group difference** and **16 is variation within groups that grouping doesn't explain**. Roughly 46% of the spread is "explained."

That proportion has a name you will meet constantly: it is what **R²** measures, and it is what **eta-squared (η²)** measures in ANOVA. Same number, different tradition.

**What we have not done:** decided whether that difference is *bigger than chance would produce*. That requires dividing each piece by its degrees of freedom and comparing them — which is precisely what the F test is, and which is Course S2. Right now, the split itself is the point.

---

### 📐 The shorthand

| Written | Said aloud | Means |
|---|---|---|
| **SS_total** | "ess-ess total" | spread of all scores measured from the grand average |
| **SS_between** | "ess-ess between" | spread explained by group membership |
| **SS_within** | "ess-ess within" | spread left inside groups |
| **x̄_grand** | "ex-bar grand" | the average of everything |
| **x̄_j** | "ex-bar jay" | the average of group *j* (*j* = "which group") |

```
SS_total   = sum over all scores of (score − grand average)²
SS_between = sum over groups of  n_group × (group average − grand average)²
SS_within  = sum over all scores of (score − own group's average)²

           SS_total = SS_between + SS_within
```

Other names for the same things, which you *will* meet: SS_between is also called **SS_model**, **SS_effect**, or **SS_regression**. SS_within is also **SS_residual** or **SS_error**. Different fields, identical quantities.

---

## 2 · Hand computation

### Exercise 3.1 — split one deviation
For the score **3** in Group A: compute its distance from the grand average, then split it into the two steps. Confirm they add back.

### Exercise 3.2 — a fresh partition
| Group | Scores |
|---|---|
| **X** | 2, 4, 6 |
| **Y** | 8, 10, 12 |

Compute both group averages, the grand average, then SS_total, SS_between, SS_within. **Verify the partition holds.**

### Exercise 3.3 — what proportion is explained?
Using 3.2, compute SS_between ÷ SS_total. Compare it to the 46% from the worked example. Which dataset has groups that matter more, and can you see why just by looking at the numbers?

### Exercise 3.4 — the extreme cases
Invent (don't compute yet — predict first, then check):
(a) a dataset where **SS_between is zero**. What must be true of the group averages?
(b) a dataset where **SS_within is zero**. What must be true inside each group?

Then build a small example of each and confirm.

### Exercise 3.5 — three groups
| Group | Scores |
|---|---|
| P | 1, 3 |
| Q | 5, 7 |
| S | 9, 11 |

Same partition, three groups this time. Does the identity still hold?

---

## 3 · R *(20 min)*

```r
score <- c(3, 5, 7, 6, 8, 10)
group <- factor(c("A","A","A","B","B","B"))

grand <- mean(score)                       # 6.5
group_means <- tapply(score, group, mean)  # A = 5, B = 8

ss_total <- sum((score - grand)^2)                       # 29.5
ss_within <- sum((score - group_means[group])^2)         # 16
ss_between <- sum(table(group) * (group_means - grand)^2) # 13.5

ss_between + ss_within   # 29.5 — the partition
ss_between / ss_total    # 0.4576 — proportion explained
```

That third line is worth pausing on: `group_means[group]` swaps each score for *its own group's average*, so the subtraction gives within-group deviations in one step.

Now — this same partition is what R prints when you run an ANOVA. You haven't been taught ANOVA yet; run it anyway and look only at the SS column:

```r
summary(aov(score ~ group))
```

You will see **13.5** and **16** in that output. That is the entire content of the table you just computed by hand. The extra columns (df, MS, F, p) are Course S2 — and by then you will already know where the two numbers came from.

---

## 4 · Cards

- Every deviation from the grand average splits into → (group average − grand average) + (score − group average)
- SS_total = → SS_between + SS_within
- SS_between measures → spread explained by which group a score is in
- SS_within measures → spread inside groups, unexplained by grouping
- SS_between ÷ SS_total gives → the proportion of spread explained (this is R² / η²)
- Other names for SS_between → SS_model, SS_effect, SS_regression
- Other names for SS_within → SS_residual, SS_error
- When is SS_between zero? → when all group averages are identical
- When is SS_within zero? → when every score inside a group is identical

---

## Check before the quiz

- [ ] I can split a single deviation into its two parts, out loud
- [ ] I computed a full partition by hand and it summed correctly
- [ ] I did the three-group version and it still worked
- [ ] I can say what SS_between ÷ SS_total means
- [ ] I ran `aov()` and found my two hand-computed numbers in the output

**Day 7: the Week 1 quiz.** Ungraded, multi-format. What you miss decides Week 2.

---

[← Session 2](session-2.md) · [Quiz →](quiz.md) · [Course](../README.md)
