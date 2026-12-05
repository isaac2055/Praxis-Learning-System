# S1 · Week 1 · Quiz

**Day 7 · ~45 min · UNGRADED**

> This score is not recorded anywhere. Its only job is to decide what Week 2 contains.
> **"I don't know" is the most useful answer you can give when it's true** — it tells me exactly where to teach. A lucky guess sends me the wrong way.
> Closed book. Pen for the computations. Paste answers in chat.

---

## PART A — Multiple choice *(6)*

**1.** Deviations from the average always add to zero because
(a) they are squared later anyway (b) the average is the total shared out equally, so subtracting it from every score removes exactly the total (c) there are equal numbers above and below (d) of rounding

**2.** We square deviations rather than dropping their minus signs mainly because
(a) it is easier to compute (b) squares are smooth, and they let one far-out score take over the total (c) it makes the answer smaller (d) tradition

**3.** The average is special because it
(a) is always in the middle of the range (b) minimises the sum of squared distances (c) equals the median (d) has no deviations

**4.** Sample variance divides by *n* − 1 because
(a) samples are smaller than populations (b) it makes the result more conservative (c) one degree of freedom was spent estimating the average (d) it avoids dividing by zero

**5.** SS_within measures
(a) spread explained by group membership (b) spread inside groups, unexplained by grouping (c) the total spread (d) the difference between group averages

**6.** If every group has exactly the same average, then
(a) SS_within = 0 (b) SS_between = 0 (c) SS_total = 0 (d) the partition fails

---

## PART B — Computation *(5 · show your work)*

> **Group 1:** 4, 6, 8  **Group 2:** 10, 12, 14

**7.** Both group averages, and the grand average.
**8.** SS_total.
**9.** SS_within.
**10.** SS_between. **Verify the partition holds.**
**11.** Using **Group 1 alone**, compute its sample variance and standard deviation.

---

## PART C — Explain in words *(4 · 2–3 sentences, no formulas)*

**12.** Why can't you measure spread by averaging the raw deviations?

**13.** Explain the "forced last number" argument for degrees of freedom.

**14.** Why does measuring spread around a *sample's own* average give an answer that is too small?

**15.** In plain English, what does it mean to say a sum of squares "splits into two parts"?

---

## PART D — Reading R *(3)*

**16.** What does each line give you?
```r
x <- c(4, 6, 8)
mean(x)
sum((x - mean(x))^2)
var(x)
```

**17.** A colleague writes `sum((x - mean(x))^2) / length(x)` and calls it the variance. What have they done, and is it wrong?

**18.** You run `sum(x - mean(x))` and R prints `4.440892e-16` instead of `0`. What is going on, and should you worry?

---

## PART E — Say the notation aloud *(2)*

**19.** Translate into an English sentence: **Σ(x − x̄)²**

**20.** What is the difference between **Σ** and **σ**?

---

## After

Paste your answers. Wrong answers are more informative than right ones — **Week 2 is written from what this finds.**

---

[← Session 3](session-3.md) · [Course](../README.md) · [Notation](../../NOTATION.md)
