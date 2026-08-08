# S1 · Week 2 · Quiz

**Day 7 · ~45 min · UNGRADED**

> Not recorded. Its job is to decide Week 3.
> **Say "I don't know" where it's true.** Closed book, pen for the arithmetic. Paste answers in chat.

---

## PART A — Multiple choice *(6)*

**1.** Covariance is computed by
(a) squaring each deviation (b) multiplying each pair of deviations together (c) dividing X by Y (d) averaging the two variables

**2.** Two people, both *below* average on X and Y. Their contribution to the sum of products is
(a) negative (b) positive (c) zero (d) impossible to say

**3.** cov(x, x) equals
(a) 1 (b) 0 (c) the variance of x (d) the SD of x

**4.** The main problem with reporting a raw covariance is that
(a) it can be negative (b) its size depends on the units (c) it is always small (d) it needs a large sample

**5.** A correlation of .40 means the two variables share
(a) 40% of variance (b) 16% of variance (c) 63% of variance (d) 20% of variance

**6.** For simple regression with one predictor, R² and *r*² are
(a) unrelated (b) roughly similar (c) identical (d) inverses of each other

---

## PART B — Computation *(6 · show your work)*

> **X:** 2, 4, 6, 8  **Y:** 5, 6, 9, 12

**7.** Both averages; both deviation columns.
**8.** SS_x, SS_y, and SP.
**9.** The correlation *r*, and *r*².
**10.** The slope and intercept of the regression line. Write the prediction rule.
**11.** The four predicted values, and the four residuals.
**12.** SS_model and SS_residual. **Verify the partition against SS_y.**

---

## PART C — Explain in words *(4 · 2–3 sentences, no formulas)*

**13.** Why does multiplying two deviations detect whether variables move together?

**14.** What does dividing covariance by the two standard deviations accomplish?

**15.** A relationship is strong but shaped like an upside-down U. What will *r* be, and why?

**16.** In your own words: what is the difference between SS_model and SS_residual?

---

## PART D — Reading R *(3)*

**17.** What does each line give you?
```r
cor(x, y)
cor(x, y)^2
lm(y ~ x)
```

**18.** `sum(residuals(fit))` prints something like `-2.2e-16`. What does that tell you, and why is it not zero exactly?

**19.** A colleague reports *r* = .85 and concludes X causes Y. Give the two alternative explanations their correlation is equally consistent with.

---

## PART E — Connect the two weeks *(1)*

**20.** Week 1 split a sum of squares using **groups**; Week 2 split one using a **line**. Write three sentences on what the two partitions have in common, naming the corresponding pieces.

---

Paste your answers. **Week 3 is written from what this finds.**

---

[← Session 3](session-3.md) · [Course](../README.md) · [Notation](../../NOTATION.md)
