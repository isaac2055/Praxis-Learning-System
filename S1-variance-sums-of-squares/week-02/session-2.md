# S1 · Week 2 · Session 2
## Correlation — covariance with the units removed

**2 hours** — Concept (40) → Hand computation (50) → R (20) → Cards (20)

> Session 1 ended with a broken tool: covariance gets the direction right but its size depends on what you measured in. This session fixes it — and the fix produces the single most-reported number in psychology.

---

## 1 · Concept

### The fix, in one idea

The problem: covariance is in units of "X-units × Y-units," so its size is arbitrary.

The solution is the one you'd use for any units problem — **divide by the units.** Specifically, divide the covariance by the spread of X and the spread of Y. Both are measured in their own variables' units, so the units cancel and what's left is a pure number.

> **correlation = covariance ÷ (SD of X × SD of Y)**

That's it. Correlation is covariance wearing no units.

### What you get for free

Because the units cancel, correlation always lands between **−1 and +1**. Always, for any two variables, in any field.

| Value | Meaning |
|---|---|
| **+1** | perfect positive — every point on one upward line |
| **around 0** | no linear relationship |
| **−1** | perfect negative — every point on one downward line |

And because it's unit-free, a correlation of .40 between hours and marks is directly comparable to a correlation of .40 between temperature and ice-cream sales. **That comparability is the whole point.**

### The worked example

From Session 1: hours 1–5, scores 3–11, covariance **5**.

We need both standard deviations.

**Hours:** average 3, deviations −2, −1, 0, 1, 2, so SS = 4+1+0+1+4 = **10**.
Variance = 10 ÷ 4 = 2.5, SD = √2.5 ≈ **1.581**

**Scores:** average 7, deviations −4, −2, 0, 2, 4, so SS = 16+4+0+4+16 = **40**.
Variance = 40 ÷ 4 = 10, SD = √10 ≈ **3.162**

**Correlation** = 5 ÷ (1.581 × 3.162) = 5 ÷ 5.0 = **1.00**

Exactly 1 — which is right, because those five points sit perfectly on a straight line (Y = 2X + 1). Perfect correlation confirmed by the arithmetic.

### The shortcut worth knowing

There is a tidier route that skips the standard deviations entirely. Since every division by (n−1) cancels out, you can work directly with the raw sums:

> **correlation = SP ÷ √(SS_x × SS_y)**

For our data: 20 ÷ √(10 × 40) = 20 ÷ √400 = 20 ÷ 20 = **1.00** ✓

Same answer, less arithmetic. Use whichever you find clearer — but notice what this version reveals: **correlation is built entirely out of sums of squares and sums of products.** Week 1's machinery, reused again.

### What r² means, and why it matters more than r

Square the correlation and you get a number with a genuinely useful interpretation:

> **r² = the proportion of variance in one variable that is accounted for by the other.**

A correlation of .50 sounds like "half." It isn't — .50² = **.25**, so a quarter of the variance is shared. A correlation of .30, common in social psychology, is .09 — **nine percent**.

This is the same quantity as SS_between ÷ SS_total from Week 1, Session 3, arrived at from a different direction. In Week 3 you'll see they are literally the same computation.

### Three cautions that matter more than the formula

**1 · Correlation only detects *straight-line* relationships.** If Y rises with X and then falls again — an inverted U, extremely common in psychology — the positive and negative products cancel and *r* can be near zero even though the two variables are strongly related. **Always look at the scatterplot.**

**2 · Correlation is not causation** — but understand *why*, not as a slogan. A correlation is consistent with X→Y, Y→X, or some third thing Z causing both. The number itself contains no information about which.

**3 · Outliers can dominate.** With small samples, one extreme point can create or destroy a correlation. You'll see this in the exercises.

---

### 📐 The shorthand

| Written | Said aloud | Means |
|---|---|---|
| **r** | "arr" | the correlation in your sample |
| **r²** | "arr-squared" | proportion of variance shared |
| **ρ** | "**rho**" | the correlation in the population (usually unknown) |

$$r = \frac{\text{cov}(x,y)}{s_x \, s_y} = \frac{SP}{\sqrt{SS_x \times SS_y}}$$

```
r  = covariance ÷ (SD of X × SD of Y)
   = sum of products ÷ square root of (SS_x × SS_y)

r² = proportion of variance shared
```

---

## 2 · Hand computation

### Exercise 2.1 — the worked example
Reproduce *r* = 1.00 both ways: via the SDs, and via the SP/√(SS×SS) shortcut. Confirm they agree.

### Exercise 2.2 — a realistic correlation
| X | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| **Y** | **3** | **6** | **6** | **9** | **11** |

Compute *r* using the shortcut. Then compute *r*² and state in a sentence what it means.

### Exercise 2.3 — the units test
Multiply every Y in 2.2 by 10 and recompute *r*. Compare to what happened to the *covariance* in Session 1's Exercise 1.6. **What is the point of correlation, in one sentence?**

### Exercise 2.4 — perfect negative
| X | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| **Y** | **11** | **9** | **7** | **5** | **3** |

Predict *r* before computing. Then compute.

### Exercise 2.5 — the curve trap
| X | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| **Y** | **2** | **5** | **6** | **5** | **2** |

Sketch these five points on paper first. Is there a relationship? Now compute *r*.
**Explain the discrepancy in two sentences.**

### Exercise 2.6 — r versus r²
Fill in the table, then write one sentence about what it shows:

| r | .90 | .70 | .50 | .30 | .10 |
|---|---|---|---|---|---|
| **r²** | ? | ? | ? | ? | ? |

---

## 3 · R *(20 min)*

```r
hours <- c(1, 2, 3, 4, 5)
score <- c(3, 5, 7, 9, 11)

cor(hours, score)                       # 1
cov(hours, score) / (sd(hours) * sd(score))   # same, the long way

messy <- c(3, 6, 6, 9, 11)
cor(hours, messy)                       # ~0.975
cor(hours, messy)^2                     # r-squared

cor(hours, messy * 10)                  # unchanged — units don't matter
```

**Now see the curve trap for yourself:**

```r
curved <- c(2, 5, 6, 5, 2)
plot(hours, curved, pch = 19, cex = 2)
cor(hours, curved)        # ~0 — despite an obvious pattern
```

A strong, clear relationship. A correlation of essentially zero. **This is why you plot before you correlate**, every time.

And the outlier problem:

```r
x <- c(1, 2, 3, 4, 5);  y <- c(2, 1, 3, 2, 3)
cor(x, y)                        # modest

x2 <- c(x, 20); y2 <- c(y, 20)   # add one extreme point
cor(x2, y2)                      # now very high — from one case
plot(x2, y2, pch = 19)
```

---

## 4 · Cards

- correlation → covariance ÷ (SD of X × SD of Y)
- the shortcut formula → SP ÷ √(SS_x × SS_y)
- Why is *r* bounded between −1 and +1? → the units cancel, leaving a pure ratio
- What does *r*² mean? → the proportion of variance shared between the variables
- *r* = .30 means what proportion of variance? → .09, about 9%
- What relationship does *r* fail to detect? → any non-linear one, e.g. an inverted U
- Why plot before correlating? → *r* can be ~0 for a strong curved relationship, and one outlier can create or destroy it
- ρ versus r → rho is the population correlation; r is the sample estimate

---

## Check before Session 3

- [ ] I computed *r* both ways and got the same answer
- [ ] I saw *r* stay put when the units changed
- [ ] I hit the curve trap and can explain why it happens
- [ ] I can say what *r* = .30 means in variance terms without hesitating

**Session 3:** *r*², sums of squares, and the first sight of a regression line.

---

[← Session 1](session-1.md) · [Session 3 →](session-3.md) · [Notation](../../NOTATION.md)
