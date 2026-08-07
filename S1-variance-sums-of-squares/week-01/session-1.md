# S1 · Week 1 · Session 1
## What a deviation is, and why we square it

**2 hours** — Concept (40) → Hand computation (50) → R (20) → Cards (20)

> Nothing here assumes prior statistics. Every symbol is defined where it first appears. **Do the arithmetic with a pen before opening R** — the console is for checking, not for learning.

---

## 1 · Concept

### The question

You have five numbers: **4, 7, 8, 11, 15.**

The average is 9. But averages hide things — these five numbers are *spread out*, and another set averaging 9 might be 8, 9, 9, 9, 10, which is barely spread at all. So:

> **How do you put a single number on "spread"?**

Every technique in this course is, ultimately, an answer to that question. Get this right and ANOVA, regression, and everything above them are variations on it.

### First attempt: how far is each score from the middle?

The natural move is to measure each score's distance from the mean. That distance is called a **deviation**:

$$d_i = x_i - \bar{x}$$

where $x_i$ is one score and $\bar{x}$ ("x-bar") is the mean. For our data:

| $x_i$ | 4 | 7 | 8 | 11 | 15 |
|---|---|---|---|---|---|
| $d_i = x_i - 9$ | −5 | −2 | −1 | +2 | +6 |

Sensible. Now average the deviations to get "average spread."

$$(-5) + (-2) + (-1) + 2 + 6 = 0$$

**Zero.** And this is not bad luck.

### Why deviations always sum to zero

This is not a coincidence about these numbers — it is *what the mean is*. The mean is the **balance point** of the data: the point where the pull of everything below it exactly cancels the pull of everything above.

Algebraically, for $n$ scores:

$$\sum(x_i - \bar{x}) = \sum x_i - n\bar{x}$$

and since $\bar{x} = \frac{\sum x_i}{n}$, we have $n\bar{x} = \sum x_i$, so the whole thing is $\sum x_i - \sum x_i = 0$. **Always. For any dataset.**

So averaging raw deviations can never work. The signs destroy the information. We need to remove them.

### Two ways to remove a sign

| Option | What it gives |
|---|---|
| **Absolute value** $\lvert d_i \rvert$ | 5, 2, 1, 2, 6 — sums to 16 |
| **Square** $d_i^2$ | 25, 4, 1, 4, 36 — sums to 70 |

Both work. Statistics went almost entirely with **squaring**, for three reasons:

1. **Large deviations matter more.** Squaring makes a deviation of 6 contribute 36 while a deviation of 1 contributes 1 — a 36:1 ratio, not 6:1. Being badly wrong is treated as much worse than being slightly wrong.
2. **Squares are smooth.** $d^2$ is differentiable everywhere; $\lvert d \rvert$ has a corner at zero. This matters enormously once we start *minimising* things — which is what regression does.
3. **The deep reason — the mean is already a least-squares answer.** See below.

### The idea the whole course rests on

Add up the squared deviations and you get a quantity called the **sum of squares**:

$$SS = \sum (x_i - \bar{x})^2 = 70$$

Now here is the fact that makes squaring more than a convenience. Compute SS not around the mean, but around some *other* value — say 8, or 10. You will find the total is **larger**. Always.

> **The mean is precisely the number that makes the sum of squared deviations as small as it can possibly be.**

That is what "least squares" means, and you will meet the phrase again in every module of this course. When you fit a regression line later, you are doing exactly this — finding the line that minimises a sum of squared deviations. The mean is simply the simplest possible case: a model with no predictors at all.

You will verify this by hand in a moment. Don't take it on faith.

### One deliberate loose end

You may expect variance to be $SS / n$ — the "average squared deviation." It is nearly that, but not quite: the standard formula divides by $n-1$, not $n$.

**Leave that alone for now.** Session 2 is about exactly why, and the reason is worth its own two hours.

---

## 2 · Hand computation

> Pen and paper. No console.

### Exercise 1.1 — deviations sum to zero
For **12, 15, 18, 27**: compute the mean, list the four deviations, and confirm they sum to zero.

### Exercise 1.2 — compute a sum of squares
Using the same data, square each deviation and total them. That total is $SS$.

### Exercise 1.3 — the least-squares demonstration *(the important one)*
Return to **4, 7, 8, 11, 15**, whose mean is 9 and whose $SS$ is 70.

Compute the sum of squared deviations around each of these candidate centres instead:

| Centre | Sum of squared deviations |
|---|---|
| 8 | ? |
| 9 *(the mean)* | 70 |
| 10 | ? |
| 11 | ? |

Then answer: which centre gives the smallest total, and does anything beat the mean?

### Exercise 1.4 — find the pattern
Look at your four answers. Compare each to 70, and compare that difference to how far the centre sat from the mean.

State the rule you have found in one sentence. *(Hint: it involves $n$ and the squared distance from the mean.)* Then test your rule by predicting $SS$ around 13 **before** computing it.

### Exercise 1.5 — absolute vs squared
Compute the sum of *absolute* deviations for 4, 7, 8, 11, 15 around 9, then around 8. Does the mean minimise that total too? What does your answer suggest about why "least squares" and "least absolute deviations" are different criteria?

---

## 3 · R *(20 min — checking, not learning)*

Only open the console once the exercises above are done on paper.

```r
x <- c(4, 7, 8, 11, 15)

mean(x)                    # 9
x - mean(x)                # the deviations
sum(x - mean(x))           # ~0  (see note)
(x - mean(x))^2            # the squared deviations
sum((x - mean(x))^2)       # 70  — the sum of squares
```

**Note on that third line.** R may print something like `1.776357e-15` rather than a clean `0`. That is not an error in your reasoning — it is floating-point arithmetic, which stores decimals with finite precision. The true value is zero; the computer is off by about 0.000000000000002.

Now verify Exercise 1.3 mechanically:

```r
ss_around <- function(centre) sum((x - centre)^2)

sapply(8:11, ss_around)          # SS at centres 8, 9, 10, 11

candidates <- seq(7, 11, by = 0.1)
plot(candidates, sapply(candidates, ss_around), type = "l",
     xlab = "candidate centre", ylab = "sum of squared deviations")
abline(v = mean(x), lty = 2)
```

Look at that curve. It is a parabola with its lowest point exactly at the mean. **That picture is the course in one image** — every model you fit from here on is a search for the bottom of a curve like it.

---

## 4 · Cards

Generate for Anki, both directions where sensible:

- deviation → $x_i - \bar{x}$
- Why do deviations always sum to zero? → the mean is the balance point; $\sum x_i - n\bar{x} = 0$
- Two ways to remove the sign of a deviation → absolute value; squaring
- Three reasons squaring won → weights large deviations more · differentiable · the mean already minimises it
- sum of squares → $\sum(x_i - \bar{x})^2$
- What is special about the mean, in least-squares terms? → it minimises the sum of squared deviations
- $SS$ around $(\bar{x} + c)$ → $SS_{min} + nc^2$

---

## Check before Session 2

- [ ] I can state, without looking, why deviations sum to zero
- [ ] I computed $SS$ by hand for two datasets
- [ ] I verified that no centre beats the mean, and found the rule in 1.4
- [ ] I can say what "least squares" means in one sentence

**Session 2:** why variance divides by $n-1$ — degrees of freedom, built from scratch.

---

[← Week 1](../README.md) · [Course](../README.md) · [Program](../../README.md)
