# S1 · Week 2 · Session 3
## Where r² actually comes from — and the first regression line

**2 hours** — Concept (40) → Hand computation (50) → R (20) → Cards (20)

> Session 2 said *r*² is "the proportion of variance shared" and asked you to take it on trust. This session shows you where that number comes from — and in doing so, draws the first regression line of the course.
> By the end you will have seen the **same partition twice**: once with groups (Week 1), once with a line. They turn out to be the same thing.

---

## 1 · Concept

### A better guess than the average

Suppose you must predict someone's exam score and you know nothing else about them. Your best guess is **the average** — Week 1 proved it, since the average minimises the sum of squared errors.

Now suppose you *do* know something: how many hours they studied. If hours and scores are related, you should be able to do better than the average.

A **regression line** is exactly that: the rule that converts what you know (hours) into a prediction (score).

### The data

| Person | Hours (X) | Score (Y) |
|---|---|---|
| 1 | 1 | 3 |
| 2 | 2 | 6 |
| 3 | 3 | 6 |
| 4 | 4 | 9 |
| 5 | 5 | 11 |

Average hours **3**, average score **7**. From Session 1's method: SP = **19**, SS_x = **10**, SS_y = **38**.

### Building the line from things you already have

A straight line needs a slope and a starting height. Both come from quantities you computed last session:

> **slope = SP ÷ SS_x** = 19 ÷ 10 = **1.9**

Read it as: *for every extra hour, the predicted score rises by 1.9 marks.*

The line must pass through the point (average X, average Y) — the balance point of the data in both directions. That fixes the height:

> **intercept = average Y − (slope × average X)** = 7 − (1.9 × 3) = **1.3**

So the prediction rule is: **predicted score = 1.3 + 1.9 × hours**

### Three numbers per person

Now each person has *three* score values attached to them, and the difference between them is everything:

| Person | Actual Y | **Predicted** Ŷ | Average Ȳ |
|---|---|---|---|
| 1 | 3 | 3.2 | 7 |
| 2 | 6 | 5.1 | 7 |
| 3 | 6 | 7.0 | 7 |
| 4 | 9 | 8.9 | 7 |
| 5 | 11 | 10.8 | 7 |

*(Ŷ, "why-hat", is the standard symbol for a predicted value.)*

### The same split as Week 1 — but with a line

Take person 5. Their score is 11; the average is 7. So they sit **4 above average**. Split that journey into two steps:

| Step | Calculation | Distance |
|---|---|---|
| From the average to **what the line predicts** | 10.8 − 7 | **3.8** |
| From the prediction to **their actual score** | 11 − 10.8 | **0.2** |
| | **total** | **4.0** ✓ |

The first part is **explained by hours** — the line moved us there using information. The second part is **left over** — the line got it slightly wrong.

> **(actual − average) = (predicted − average) + (actual − predicted)**

Compare that to Week 1, Session 3:

> (score − grand average) = (group average − grand average) + (score − group average)

**Identical structure.** In Week 1 the explanation was *which group you're in*; here it is *where the line puts you*. The grouping has been replaced by a line, and nothing else changed.

### And so the sums of squares split the same way

> **SS_total = SS_model + SS_residual**

- **SS_model** — add up (predicted − average)², the spread the line accounts for
- **SS_residual** — add up (actual − predicted)², the spread it misses

**Computing SS_residual** for our data — the leftovers are −0.2, +0.9, −1.0, +0.1, +0.2:

0.04 + 0.81 + 1.00 + 0.01 + 0.04 = **1.90**

**Computing SS_model** — predictions minus 7: −3.8, −1.9, 0, +1.9, +3.8:

14.44 + 3.61 + 0 + 3.61 + 14.44 = **36.10**

**Check:** 36.10 + 1.90 = **38.00** = SS_total ✓

### R² — finally, where it comes from

> **R² = SS_model ÷ SS_total** = 36.10 ÷ 38 = **0.95**

And from Session 2, the correlation for this data was *r* = 0.9747, so *r*² = **0.95**.

> **The same number.** R² and *r*² are not analogous — for a single predictor they are *identical*, because they are two routes to the same ratio of sums of squares.

That is what "95% of the variance explained" actually means: of the 38 units of squared spread in exam scores, the line accounts for 36.1 and leaves 1.9 unexplained.

### Why this session matters more than it looks

You have now seen the partition **twice**, in two apparently different settings:

| | What explains the spread | Explained piece | Leftover piece |
|---|---|---|---|
| **Week 1, S3** | group membership | SS_between | SS_within |
| **Week 2, S3** | a regression line | SS_model | SS_residual |

They are the same operation. This is why ANOVA and regression turn out to be one technique wearing two names — a fact that will be proved properly in Course S3, and that you have now effectively already seen.

---

### 📐 The shorthand

| Written | Said aloud | Means |
|---|---|---|
| **Ŷ** | "**why-hat**" | the predicted value of Y |
| **b** | "bee" | the slope |
| **a** | "ay" | the intercept |
| **SS_model** | "ess-ess model" | spread the line explains |
| **SS_residual** | "ess-ess residual" | spread it doesn't |
| **R²** | "arr-squared" | SS_model ÷ SS_total |

```
slope     = SP ÷ SS_x
intercept = average Y − (slope × average X)
Ŷ         = intercept + slope × X

SS_total  = SS_model + SS_residual
R²        = SS_model ÷ SS_total       (= r², for one predictor)
```

---

## 2 · Hand computation

### Exercise 3.1 — build the line
Using X = 1,2,3,4,5 and Y = 3,6,6,9,11: compute the slope and intercept from SP and SS_x, and write out the prediction rule.

### Exercise 3.2 — the five predictions
Use your rule to compute Ŷ for each person. Check against the table above.

### Exercise 3.3 — the full partition
Compute SS_residual and SS_model by hand. **Verify they sum to SS_total = 38.**

### Exercise 3.4 — R² two ways
(a) R² = SS_model ÷ SS_total. (b) *r*² from Session 2's correlation. Confirm they match, and write one sentence explaining why they must.

### Exercise 3.5 — a new dataset, start to finish
| X | 2 | 4 | 6 | 8 |
|---|---|---|---|---|
| **Y** | **5** | **6** | **9** | **12** |

Averages → SS_x, SS_y, SP → slope, intercept → predictions → SS_model, SS_residual → R².
Verify the partition. *(Take your time; this is the whole course so far in one problem.)*

### Exercise 3.6 — the residuals sum to zero
Add up the five residuals from 3.3. What do you get, and **why** — which Week 1 fact does this echo?

### Exercise 3.7 — the two partitions side by side
In two or three sentences, explain what plays the role of "group average" when the explanation is a regression line instead of a grouping.

---

## 3 · R *(20 min)*

```r
hours <- c(1, 2, 3, 4, 5)
score <- c(3, 6, 6, 9, 11)

fit <- lm(score ~ hours)     # "lm" = linear model
fit                          # intercept 1.3, slope 1.9 — your hand numbers

fitted(fit)                  # the five predictions
residuals(fit)               # the five leftovers
sum(residuals(fit))          # ~0

ss_total <- sum((score - mean(score))^2)          # 38
ss_res   <- sum(residuals(fit)^2)                 # 1.9
ss_model <- sum((fitted(fit) - mean(score))^2)    # 36.1

ss_model + ss_res            # 38 — the partition
ss_model / ss_total          # 0.95 — R²

summary(fit)$r.squared       # 0.95, straight from R
cor(hours, score)^2          # 0.95 — the same number again
```

**Draw it:**

```r
plot(hours, score, pch = 19, cex = 1.5, ylim = c(0, 12))
abline(fit, lwd = 2)                      # the regression line
abline(h = mean(score), lty = 2)          # the average, for comparison
segments(hours, fitted(fit), hours, score, col = "red")   # the residuals
```

The dashed line is your prediction with no information. The solid line is your prediction *using hours*. The red segments are what's still unexplained — and their squared total is 1.9 out of 38.

---

## 4 · Cards

- slope of a regression line → SP ÷ SS_x
- intercept → average Y − (slope × average X)
- Ŷ ("why-hat") → the predicted value of Y
- (actual − average) splits into → (predicted − average) + (actual − predicted)
- SS_total = → SS_model + SS_residual
- R² → SS_model ÷ SS_total
- Relationship between R² and r² with one predictor → identical
- Why do residuals sum to zero? → same reason deviations do; the line passes through the balance point
- The line always passes through which point? → (average X, average Y)
- Week 1's SS_between corresponds to → SS_model; SS_within corresponds to SS_residual

---

## Check before the quiz

- [ ] I built a regression line by hand from SP and SS_x
- [ ] I computed SS_model and SS_residual and they summed to SS_total
- [ ] I got the same R² two different ways
- [ ] I can explain what replaces "group average" when the explainer is a line
- [ ] I drew the plot and can point at what the red segments are

**Day 7: the Week 2 quiz.**

---

[← Session 2](session-2.md) · [Quiz →](quiz.md) · [Course](../README.md)
