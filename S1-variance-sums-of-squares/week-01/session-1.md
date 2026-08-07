# S1 · Week 1 · Session 1
## What a deviation is, and why we square it

**2 hours** — Concept (40) → Hand computation (50) → R (20) → Cards (20)

> Nothing here assumes prior statistics.
> **Everything appears in plain English and real numbers first.** Symbols show up afterwards, as shorthand for something you already understand — never before. If a symbol ever looks like noise, it's in [NOTATION.md](../../NOTATION.md) with instructions for saying it out loud.
> **Do the arithmetic with a pen before opening R.** The console is for checking, not for learning.

---

## 1 · Concept

### The question

You have five numbers: **4, 7, 8, 11, 15.**

Their average is 9. But averages hide things. Another set of five numbers — 8, 9, 9, 9, 10 — also averages 9, and yet those numbers are all bunched together while the first set is scattered.

So the question this entire course grows out of:

> **How do you put a single number on "spread"?**

Answer that properly and ANOVA, regression, and everything above them turn out to be variations on it.

### First attempt — how far is each score from the middle?

The obvious move: measure how far each score sits from the average. That distance is called a **deviation**.

For our numbers, the average is 9, so:

| Score | 4 | 7 | 8 | 11 | 15 |
|---|---|---|---|---|---|
| **minus the average (9)** | −5 | −2 | −1 | +2 | +6 |

Now average those five distances to get "typical spread." Add them:

**−5 + −2 + −1 + 2 + 6 = 0**

**Zero.** And that is not bad luck with these particular numbers.

### Why the deviations always add to zero

This happens *every time*, for *every dataset* — and the reason tells you what an average actually is.

**The average is the balance point of the data.** Picture the numbers as weights on a plank. The average is where you'd put the fulcrum so it balances. Everything below pulls down on one side, everything above pulls on the other, and at the balance point those pulls cancel exactly.

So the distances below the average and the distances above it must cancel to zero. That's not a property of your data — it's the *definition* of the balance point.

Which means: **averaging raw distances can never measure spread.** The plus and minus signs destroy the information. We have to get rid of the signs.

### Two ways to get rid of a sign

| Method | Applied to −5, −2, −1, 2, 6 | Total |
|---|---|---|
| **Drop the minus signs** (absolute value) | 5, 2, 1, 2, 6 | 16 |
| **Square each one** (a negative times a negative is positive) | 25, 4, 1, 4, 36 | **70** |

Both remove the signs. Statistics went almost entirely with **squaring**. Three reasons:

**1 · Big misses count for much more.** Squaring turns a distance of 6 into 36, but a distance of 1 into just 1. That's a 36-to-1 ratio, where dropping signs would have given 6-to-1. Being *badly* wrong is treated as far worse than being slightly wrong — which is usually what we want.

**2 · Squares are smooth.** If you graph the squaring function it's a clean curve; dropping minus signs makes a sharp corner. This matters later when we start finding the *lowest point* of such curves — which is exactly what fitting a regression line does.

**3 · The average is already the answer to a squaring question.** This is the deep one — next section.

### The single idea this course rests on

Add up those squared distances and you get a quantity called the **sum of squares**:

> 25 + 4 + 1 + 4 + 36 = **70**

Now try something. Instead of measuring distances from the average (9), measure them from some *other* number — say 8, or 10 — and add up the squares again.

**The total always comes out bigger.** Every time, for any dataset, from any other centre.

> ### The average is precisely the number that makes the sum of squared distances as small as it can possibly be.

That property has a name: **least squares**. You will meet the phrase in every single module of this course. When you later fit a regression line, you are doing exactly this — hunting for the line that makes a sum of squared distances as small as possible. The average is just the simplest possible version, where the "model" is a single number.

You'll verify this yourself by hand in a few minutes. Don't take it on faith.

---

### 📐 Now the shorthand

You already understand everything above. Here are the symbols people use to write it down — nothing new, just abbreviation.

| Written | Said aloud | Means |
|---|---|---|
| **n** | "en" | how many scores you have — here, 5 |
| **x** | "ex" | a score |
| **x̄** | "**ex-bar**" | the average of the scores — here, 9 |
| **x − x̄** | "ex minus ex-bar" | one score minus the average — a **deviation** |
| **Σ** | "**sigma**" | "add up everything after this" |

So the formula for sum of squares:

**SS = Σ (x − x̄)²**

reads out loud as:

> *"Take each score, subtract the average, square the result, and add them all up."*

That's it. Eleven words, compressed into six symbols. The symbols exist so nobody has to write the sentence out every time — **not** because the idea is complicated.

Plain-text version, if that's easier to hold onto:

```
SS = sum of (each score − average), each one squared
```

---

### One loose end, deliberately left

You might reasonably expect that to get variance you'd divide the sum of squares by how many scores there are — 70 ÷ 5. That's *nearly* right. The standard formula divides by **one less than** the number of scores: 70 ÷ 4.

**Leave that alone for now.** Session 2 is entirely about why, and the reason deserves its own two hours.

---

## 2 · Hand computation

> Pen and paper. Console closed.

### Exercise 1.1 — the distances add to zero
For the numbers **12, 15, 18, 27**: find the average, write down the four distances from it, and confirm they add to zero.

### Exercise 1.2 — a sum of squares
Same numbers. Square each distance, add them up. That total is the sum of squares.

### Exercise 1.3 — the least-squares demonstration *(the important one)*
Back to **4, 7, 8, 11, 15** — average 9, sum of squares 70.

Now measure the distances from a *different* centre each time, square them, and total:

| Centre | Sum of squared distances |
|---|---|
| 8 | ? |
| 9 *(the average)* | 70 |
| 10 | ? |
| 11 | ? |

Then answer: **does anything beat the average?**

### Exercise 1.4 — find the pattern
Look at your four totals. For each, work out how much bigger it is than 70, and compare that to how far the centre was from 9.

Write the rule you've found as one sentence. *(Hint: it involves how many scores there are, and the distance from the average — squared.)*

Then **predict** the total for a centre of 13 using your rule, and only afterwards compute it to check.

### Exercise 1.5 — the other method
Add up the *unsquared* distances (signs dropped) around 9, then around 8. Does the average still win? What does that tell you about "least squares" versus "least absolute distances" being genuinely different rules?

---

## 3 · R *(20 min — checking, not learning)*

Open the console only once the exercises are done on paper.

```r
x <- c(4, 7, 8, 11, 15)   # store the five scores, call them x

mean(x)                   # the average: 9
x - mean(x)               # each score minus the average
sum(x - mean(x))          # add those up  -> ~0  (see note)
(x - mean(x))^2           # square each one
sum((x - mean(x))^2)      # add the squares -> 70
```

**A note on line 3.** R may print something like `1.776357e-15` instead of a clean `0`. That is *not* a mistake in your reasoning. Computers store decimals with limited precision, so tiny rounding errors accumulate. `1.776357e-15` means 0.000000000000001776 — the true answer is zero.

Now check Exercise 1.3 mechanically:

```r
ss_around <- function(centre) sum((x - centre)^2)   # a reusable recipe

sapply(8:11, ss_around)      # totals for centres 8, 9, 10, 11

# and draw the whole picture
candidates <- seq(7, 11, by = 0.1)
plot(candidates, sapply(candidates, ss_around), type = "l",
     xlab = "candidate centre", ylab = "sum of squared distances")
abline(v = mean(x), lty = 2)   # dashed line at the average
```

Look at that curve: a smooth valley whose lowest point sits exactly at the average.

**That picture is the whole course in one image.** Every model you fit from here on is a search for the bottom of a valley like that one.

---

## 4 · Cards

For Anki, both directions where it makes sense:

- What is a **deviation**? → a score minus the average
- Why do deviations always add to zero? → the average is the balance point; the pulls above and below cancel exactly
- Two ways to remove the sign of a distance → drop the minus sign (absolute value); square it
- Three reasons squaring won → big misses count more · smooth curve · the average already minimises it
- What is the **sum of squares**? → take each score, subtract the average, square it, add them all up
- What's special about the average, in least-squares terms? → no other centre gives a smaller sum of squared distances
- Say "Σ(x − x̄)²" out loud → "add up: each score minus the average, squared"

---

## Check before Session 2

- [ ] I can say, without looking, why the deviations add to zero
- [ ] I computed a sum of squares by hand for two datasets
- [ ] I confirmed no centre beats the average, and found the rule in 1.4
- [ ] I can say what "least squares" means in one sentence
- [ ] I can read **Σ(x − x̄)²** aloud as an English sentence

**Session 2:** why we divide by *one less than* the number of scores — degrees of freedom, built from scratch.

---

[← Course](../README.md) · [Notation key](../../NOTATION.md) · [Program](../../README.md)
