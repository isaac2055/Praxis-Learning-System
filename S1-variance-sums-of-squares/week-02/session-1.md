# S1 · Week 2 · Session 1
## Covariance — do two things move together?

**2 hours** — Concept (40) → Hand computation (50) → R (20) → Cards (20)

> Week 1 measured the spread of **one** variable. This week: what happens when you have **two**, and want to know whether they move together.
> The surprise is how little new machinery it takes. You already have all of it.

---

## 1 · Concept

### The new question

You have five people. For each, you know hours studied and exam score:

| Person | Hours (X) | Score (Y) |
|---|---|---|
| 1 | 1 | 3 |
| 2 | 2 | 5 |
| 3 | 3 | 7 |
| 4 | 4 | 9 |
| 5 | 5 | 11 |

Obviously these move together. But "obviously" isn't a number, and we want a number.

### Reuse the deviation

Week 1's move was: *how far is this score from its average?* Do it for both variables.

Hours average **3**. Scores average **7**.

| Person | X | X − 3 | Y | Y − 7 |
|---|---|---|---|---|
| 1 | 1 | **−2** | 3 | **−4** |
| 2 | 2 | **−1** | 5 | **−2** |
| 3 | 3 | **0** | 7 | **0** |
| 4 | 4 | **+1** | 9 | **+2** |
| 5 | 5 | **+2** | 11 | **+4** |

Now look at the two deviation columns side by side. **When one is negative, so is the other. When one is positive, so is the other.** That pattern *is* "moving together" — and there is a neat trick for detecting it.

### Multiply the deviations instead of squaring them

In Week 1 you squared each deviation — which is just multiplying it by itself. Now you have two deviations per person, so multiply **each pair together**:

| Person | X − 3 | Y − 7 | product |
|---|---|---|---|
| 1 | −2 | −4 | **+8** |
| 2 | −1 | −2 | **+2** |
| 3 | 0 | 0 | **0** |
| 4 | +1 | +2 | **+2** |
| 5 | +2 | +4 | **+8** |
| | | **sum** | **+20** |

Why this works — and it's worth seeing clearly:

- **Both above average** → positive × positive → **positive product**
- **Both below average** → negative × negative → **positive product**
- **One above, one below** → positive × negative → **negative product**

So people who are "consistent" (high on both, or low on both) push the total **up**. People who go opposite ways push it **down**. If there's no pattern at all, positives and negatives cancel and the total sits near **zero**.

That total — **20** — is called the **sum of products**. It is the two-variable cousin of the sum of squares.

### Divide by degrees of freedom, exactly as before

Same reasoning as Week 1: two averages were estimated from the data... but we still only lose one degree of freedom here, because the pairing is what matters. With 5 people:

**Covariance = sum of products ÷ (n − 1) = 20 ÷ 4 = 5**

### The connection you should not miss

Ask: what happens if you compute the covariance of a variable **with itself**?

Then both deviations are the same number, and multiplying a deviation by itself is *squaring* it. The sum of products becomes the sum of squares. The covariance becomes the variance.

> **Variance is just covariance with itself.**

You did not learn a new idea this session. You learned that Week 1's idea was a special case of a slightly bigger one.

### The problem with covariance

Covariance = 5. Is that big?

**There is no way to tell.** Change hours to minutes and every X deviation multiplies by 60 — the covariance becomes 300. Nothing about the relationship changed; only the units did.

Covariance tells you the **direction** reliably (positive, negative, or near zero) but its **size is meaningless on its own**, because it's expressed in "hours × marks," a unit nobody has intuitions about.

That is exactly the problem correlation solves — Session 2.

---

### 📐 The shorthand

| Written | Said aloud | Means |
|---|---|---|
| **SP** | "ess-pee" | sum of products |
| **cov(x, y)** | "cov of ex and why" | the covariance of X and Y |
| **s_xy** | "ess ex-why" | same thing |

```
SP        = sum of [(each X − average X) × (its own Y − average Y)]
covariance = SP ÷ (n − 1)

and note:   cov(x, x) = variance of x
```

---

## 2 · Hand computation

### Exercise 1.1 — the worked example, by hand
Reproduce the table above from scratch: both averages, both deviation columns, the products, the sum of products, the covariance.

### Exercise 1.2 — a messier pair
| X | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| **Y** | **3** | **6** | **6** | **9** | **11** |

Compute the sum of products and the covariance. Is it larger or smaller than the perfect case, and does that match your intuition?

### Exercise 1.3 — a negative relationship
| X | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| **Y** | **11** | **9** | **7** | **5** | **3** |

Predict the sign **before** computing. Then compute.

### Exercise 1.4 — no relationship
Invent five (X, Y) pairs whose covariance comes out at or near zero — *without* making all the Y values identical. Then verify.

*(Hint: you need products that cancel.)*

### Exercise 1.5 — variance is covariance with itself
Take X = 1, 2, 3, 4, 5. Compute cov(X, X) by the sum-of-products method — multiplying each X-deviation by itself. Then compute the variance of X the Week 1 way. Confirm they are the same number.

### Exercise 1.6 — the units problem
Multiply every Y in the worked example by 10 (as if changing marks to a percentage scale). Recompute the covariance. What happened, and what does that tell you about interpreting covariance sizes?

---

## 3 · R *(20 min)*

```r
hours <- c(1, 2, 3, 4, 5)
score <- c(3, 5, 7, 9, 11)

mean(hours); mean(score)
(hours - mean(hours))                       # X deviations
(score - mean(score))                       # Y deviations
(hours - mean(hours)) * (score - mean(score))   # the products
sum((hours - mean(hours)) * (score - mean(score)))  # SP = 20

cov(hours, score)      # 5
var(hours)             # 2.5
cov(hours, hours)      # 2.5  <- identical to var()
```

Now watch the units problem happen:

```r
cov(hours, score * 10)   # 50 — ten times larger, same relationship
cov(hours * 60, score)   # 300 — hours converted to minutes
```

**The relationship never changed.** Only the measuring stick did. That is why nobody reports a raw covariance.

---

## 4 · Cards

- sum of products → add up, for each case, (its X-deviation × its Y-deviation)
- Why do matching deviations give a positive product? → negative × negative and positive × positive are both positive
- covariance → sum of products ÷ (*n* − 1)
- cov(x, x) equals → the variance of x
- Covariance tells you reliably → the **direction** of a relationship
- Covariance does *not* tell you → how strong it is, because its size depends on the units
- What happens to covariance if you multiply Y by 10? → it multiplies by 10; the relationship is unchanged

---

## Check before Session 2

- [ ] I built a full deviation-product table by hand
- [ ] I predicted the sign of a negative relationship correctly before computing
- [ ] I showed that cov(x, x) is the variance
- [ ] I can say why a raw covariance is uninterpretable on its own

**Session 2:** fixing the units problem — how covariance becomes correlation.

---

[← Week 1 quiz](../week-01/quiz.md) · [Session 2 →](session-2.md) · [Notation](../../NOTATION.md)
