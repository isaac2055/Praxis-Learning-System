# S1 · Week 1 · Session 2
## Why we divide by one less than the number of scores

**2 hours** — Concept (40) → Hand computation (50) → R (20) → Cards (20)

> Session 1 left a loose end: the sum of squares was 70, there were 5 scores, and you'd expect variance to be 70 ÷ 5. It isn't. It's 70 ÷ 4.
> This session is entirely about that one subtraction. It looks like a technicality. It is actually the door into a concept — **degrees of freedom** — that reappears in every test you will ever run.

---

## 1 · Concept

### The setup

Back to **4, 7, 8, 11, 15**. Average 9, sum of squares 70.

"Variance" ought to mean *the average squared distance from the middle*. Average means divide by how many. So: 70 ÷ 5 = 14.

The actual formula divides by 4. Why would you divide by a number that isn't the count?

### The key move: you are not measuring the whole world

Here is the distinction the entire session turns on.

Sometimes your five numbers **are** everything — the whole population, all of it, nothing outside. If you measured the height of every person in a room and only care about that room, you have the population.

Almost always in research, your five numbers are a **sample** — a handful drawn from a much larger group you actually care about. You measure 200 undergraduates because you care about people, not about those 200.

When you have the population, divide by *n*. Done.

**When you have a sample, something goes subtly wrong.** Your numbers are *too tightly clustered* to represent the wider population — and the fix is that subtraction.

### Why a sample is too tightly clustered

The problem is that you had to **estimate the average from the same data you're now measuring spread around.**

Think about what the average is: from Session 1, it is the number that makes the sum of squared distances **as small as it can possibly be**. Your sample's average is custom-fitted to your sample. It sits exactly where it minimises the spread *of those particular numbers*.

But the population's true average is some other number — you don't know it, and it almost certainly isn't exactly 9. And measuring distances from that true average would give a **bigger** total, because 9 is the minimising value and nothing beats it.

So:

> Measuring spread around your sample's own average always gives you a number that is **too small** — because the sample average is exactly the value that makes it as small as possible.

Dividing by a smaller number (4 instead of 5) makes the result bigger, which corrects for it. Not a fudge — a correction with an exact size.

### Now the other way to see it: what's actually free

Here's the same fact from a different angle, and this is where the name comes from.

Suppose I tell you: *five numbers, average 9.* Then I let you pick them.

- First number: anything. Pick **4**.
- Second: anything. Pick **7**.
- Third: anything. Pick **8**.
- Fourth: anything. Pick **11**.
- Fifth: **you have no choice at all.**

Because for the average to be 9, the five numbers must total 45. You've used 4+7+8+11 = 30. The last one *has* to be 15. Not chosen — forced.

> With the average fixed, only **4 of the 5** numbers were free to vary. The last was determined by the rest.

That count — how many values were genuinely free — is called the **degrees of freedom**.

You spent one degree of freedom estimating the average. Five numbers, one estimate, **4 degrees of freedom left**. And that's the number you divide by.

### The rule, stated properly

> **Degrees of freedom = how many independent pieces of information you have left, after paying for whatever you estimated from the data.**

Every estimate you make from your data costs one. Estimate one average → lose one. Later, when you fit a regression line with three predictors, you'll estimate four things and lose four. Same logic, every time.

**Variance (of a sample)** = sum of squares ÷ degrees of freedom = 70 ÷ 4 = **17.5**

**Standard deviation** = the square root of variance = √17.5 ≈ **4.18**

### Why a square root at the end

Squaring the distances (Session 1) had a side effect: it changed the units. If your scores are in centimetres, the squared distances are in *square centimetres* — which is meaningless as a measure of spread in height.

Taking the square root at the end puts you back into the original units. **Standard deviation is the interpretable one**; variance is the one that does the mathematical work. You need both, for different reasons.

---

### 📐 Now the shorthand

| Written | Said aloud | Means |
|---|---|---|
| **df** | "dee-eff" | degrees of freedom |
| **s²** | "ess-squared" | the variance of a sample |
| **s** | "ess" | the standard deviation of a sample |
| **σ²** | "**sigma**-squared" | the variance of a whole population |

Watch out: **σ** (sigma, lowercase) means standard deviation, while **Σ** (Sigma, capital) means "add up." Same Greek letter, two completely different jobs. Context always makes it clear, but it catches everyone once.

$$s^2 = \frac{\sum (x - \bar{x})^2}{n - 1}$$

Read aloud: *"the sample variance is the sum of squared distances from the average, divided by one less than how many scores there are."*

Plain-text version:

```
variance = sum of squares ÷ (n − 1)
     SD  = square root of variance
```

---

## 2 · Hand computation

### Exercise 2.1 — the forced number
I tell you: **four** numbers with an average of **10**. The first three are 6, 9, 12.
What must the fourth be? Show how you worked it out. How many were genuinely free?

### Exercise 2.2 — variance and SD
For **4, 7, 8, 11, 15** (SS = 70):
(a) sample variance · (b) sample SD · (c) what you'd get dividing by 5 instead
(d) Which is larger, and does that match the argument above?

### Exercise 2.3 — do it from scratch
For **3, 6, 6, 9, 11, 13**: find the average, the deviations (check they sum to zero), the sum of squares, the degrees of freedom, the variance, and the SD.

### Exercise 2.4 — the correction shrinks
Compute the sample variance of **2, 4, 6** (n = 3). Then imagine the same spread with n = 30 and SS = 700: compute SS/n and SS/(n−1) and compare the *percentage* difference to the n = 3 case.

**Then answer:** for which sample size does the *n* − 1 correction matter more, and why does that make sense?

### Exercise 2.5 — say it in your own words
Two sentences, no formulas: why does dividing by *n* give an answer that is too small?

---

## 3 · R *(20 min — after the paper work)*

```r
x <- c(4, 7, 8, 11, 15)

var(x)            # 17.5  — R gives the SAMPLE variance by default (n-1)
sd(x)             # 4.18
sqrt(var(x))      # same thing

sum((x - mean(x))^2) / 4      # 17.5 — matches var()
sum((x - mean(x))^2) / 5      # 14.0 — the too-small version
```

**Worth noticing:** R's `var()` divides by *n* − 1 without asking. Nearly every statistics package assumes you have a sample, because you nearly always do.

### The demonstration that settles it

Take a population where we *know* the truth, sample from it repeatedly, and see which formula gets it right.

```r
set.seed(42)                    # so you get the same numbers I do

population <- 1:100             # our whole world: the numbers 1 to 100
true_var <- sum((population - mean(population))^2) / 100   # divide by n: population
true_var                        # 833.25

# draw 10,000 samples of 5, computing variance both ways
n_div  <- replicate(10000, { s <- sample(population, 5); sum((s-mean(s))^2)/5 })
nm1_div <- replicate(10000, { s <- sample(population, 5); sum((s-mean(s))^2)/4 })

mean(n_div)     # divides by n   -> lands well BELOW 833
mean(nm1_div)   # divides by n-1 -> lands close to 833
```

Dividing by *n* is wrong **on average, systematically** — it doesn't scatter around the truth, it sits below it. That is what "biased" means in statistics: not sloppy, but *reliably off in one direction*. Dividing by *n* − 1 removes exactly that bias.

---

## 4 · Cards

- degrees of freedom → how many values were free to vary, after paying for what you estimated from the data
- Why does a sample's spread come out too small? → the sample average is the value that minimises it; the true average would give more
- How many df when estimating one average from *n* scores? → *n* − 1
- sample variance → sum of squares ÷ (*n* − 1)
- standard deviation → square root of the variance
- Why take a square root at the end? → to return to the original units
- What does "biased" mean here? → wrong in the same direction on average, not merely imprecise
- Σ vs σ → capital Sigma = "add up"; lowercase sigma = standard deviation

---

## Check before Session 3

- [ ] I can explain the forced-last-number argument without notes
- [ ] I computed variance and SD by hand for two datasets
- [ ] I can say why dividing by *n* is *biased*, not just "slightly off"
- [ ] I ran the simulation and saw the two averages land differently

**Session 3:** sums of squares split into parts — the move that becomes ANOVA.

---

[← Session 1](session-1.md) · [Notation](../../NOTATION.md) · [Course](../README.md)
