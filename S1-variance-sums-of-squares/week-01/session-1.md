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

### Why taking the average off every score always adds back to zero

Nothing deep is going on here — it is a bookkeeping fact, and it is worth seeing on your own numbers.

Your five scores **4, 7, 8, 11, 15** add up to **45**. The average, 9, is just that 45 shared out equally: five scores, nine each. So when you take 9 off every score, you take 9 away five times over — and five nines is **45**, the whole total. You had 45 and you removed 45. There is nothing left to be left over.

Notice that 4, 7, 8, 11, 15 played no part in that argument. Only two things did: the total, and the fact that the average is the total shared out equally. That is true of every set of numbers there has ever been, so the deviations cancel every time. It is not a property of your data; it is a property of what an average *is*.

> **If you would rather have a picture than the arithmetic.** Put the five numbers as weights along a plank, and the average is where the fulcrum has to go for it to balance. Everything below 9 pulls down on one side, everything above 9 pulls down on the other, and at the balance point the two pulls are equal — which is the same statement as the deviations adding to nothing. The arithmetic above is the reason; this is only a way of seeing it.

### Why that makes it useless for measuring spread

Zero is a strange answer to "how spread out are these?", but on its own it looks like a quirk. The problem shows up when you try the same measurement on the *other* set from the beginning of this session — **8, 9, 9, 9, 10**, which also averages 9, and which is bunched tightly where yours is scattered. Take 9 off each of those too, and add them up:

| | The five numbers | Each one minus 9 | Added up |
|---|---|---|---|
| Scattered | 4, 7, 8, 11, 15 | −5, −2, −1, +2, +6 | **0** |
| Bunched | 8, 9, 9, 9, 10 | −1, 0, 0, 0, +1 | **0** |

**Same answer for both — and that is the whole problem.** One set runs from 4 to 15, the other never leaves 8 to 10, and this measurement cannot tell them apart. It cannot tell *any* two sets apart, because it returns zero for all of them. A number that is always zero carries no information.

Be clear about which half failed. Measuring each score's distance from the middle was the right instinct, and we are keeping it — look at the two "minus 9" columns above and you can see the scattered set's distances are plainly bigger. What went wrong is only the *adding up*: the minus signs cancel the plus signs, so the total throws away the sizes we just worked out. Stop the signs from cancelling and the distances survive.

### Two ways to get rid of a sign

| Method | Applied to −5, −2, −1, 2, 6 | Total |
|---|---|---|
| **Drop the minus signs** (absolute value) | 5, 2, 1, 2, 6 | 16 |
| **Square each one** (a negative times a negative is positive) | 25, 4, 1, 4, 36 | **70** |

Both remove the signs. Statistics went almost entirely with **squaring**. Three reasons:

**1 · One big distance takes over the total.** Look at the 70 in the table above. The distance of 6 turns into 36, which is more than half of that 70 on its own — one score decides most of the answer. Drop the minus signs instead and the same 6 is only 6 out of 16. That is what squaring does: it makes the total mostly about the scores that sit furthest out. And that is what you want from a measure of spread. A set with one score a long way out really is more spread than a set where everything sits close, so the number ought to say so loudly.

**2 · Squares make a smooth bowl.** In a moment you will add up the squared distances measured from several different centres, not just from 9. Plot those totals and squaring gives a smooth curve with one clear lowest point; dropping the minus signs gives a shape with a sharp corner in it. The bottom of a smooth bowl can be found by calculation; a corner cannot. Finding that lowest point is exactly what fitting a regression line does.

**3 · Squaring is what puts the average at the bottom.** With squares, the smallest total sits at 9, the average. Drop the minus signs instead and it does not. Measured from 9 those distances are 5, 2, 1, 2, 6, adding to **16** — the number in the table above. Measured from 8 they are 4, 1, 0, 3, 7, adding to **15**, which is smaller. So that method's best centre is 8: the median, the middle score, not the average. Squaring is the choice that makes the ordinary average the best centre; the other would have built statistics around a different number. You confirm this by hand in Exercise 1.5.

### The single idea this course rests on

Add up those squared distances and you get a quantity called the **sum of squares**:

> 25 + 4 + 1 + 4 + 36 = **70**

**That is the answer to the question this session opened with:** *how do you put a single number on how spread out a set of scores is?* Seventy is that number for these five. Try it on the bunched set from the first page — 8, 9, 9, 9, 10, which has the same average of 9. Its distances are −1, 0, 0, 0, 1, so its sum of squares is 1 + 0 + 0 + 0 + 1 = **2**. Seventy against two. The averages could not tell those two sets apart; this number does, and it reads the obvious way round — the bigger it is, the more spread out the scores are. Variance and standard deviation, whose names you already know, are both built directly out of it.

Now try something. Instead of measuring distances from the average (9), measure them from some *other* number — say 8, or 10 — and add up the squares again.

**The total always comes out bigger.** Every time, for any dataset, from any other centre.

> ### The average is precisely the number that makes the sum of squared distances as small as it can possibly be.

Being the number that makes the sum of squared distances smallest is what **least squares** names. You will meet the phrase in every single module of this course. When you later fit a regression line, you are doing exactly this — hunting for the line that makes a sum of squared distances as small as possible. The average is just the simplest possible version, where the "model" is a single number.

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

The sum of squares keeps growing as you add scores — fifty scores will out-total five however tightly the fifty sit together — so you cannot compare it between groups of different sizes.

Here is that happening on the smallest example there is. Two sets, the second being the first written out twice, so they are spread *identically*:

| The scores | Average | Sum of squares | Divided by how many |
|---|---|---|---|
| 2, 4, 6 | 4 | 4 + 0 + 4 = **8** | 8 ÷ 3 = **2.67** |
| 2, 4, 6, 2, 4, 6 | 4 | 8 + 8 = **16** | 16 ÷ 6 = **2.67** |

Read as spread — bigger means more spread out — those totals say the second set is twice as scattered as the first. It is not — it is the same numbers again. The last column is the repair: divide the total by how many scores went into it and you get a figure *per score*, the same for both, as it should be. That per-score figure is the **variance**. Do it to your own five scores and you get 70 ÷ 5 = **14**.

Except the standard formula does not divide by 5. It divides by **one less than** the number of scores: 70 ÷ 4 = **17.5**. Nothing you have done is wrong, and 14 is the answer the reasoning above gives. Session 2 is entirely about why the extra step is needed.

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

Each number you try is a **centre** — just a candidate for the middle, 9 being the one you have used so far. Measure from a different centre each time: go back to the five original scores **4, 7, 8, 11, 15** (not to the squares you just added), subtract the centre from each one, square each result, and add the five squares.

| Centre | Sum of squared distances |
|---|---|
| 8 | ? |
| 9 *(the average)* | 70 |
| 10 | ? |
| 11 | ? |

Then answer: **does any other centre leave a smaller total than 70?**

Once you have the four totals, Exercise 1.4 explains why no centre ever can: the gap above 70 is always (how far you moved)² × (how many scores), and that quantity is never negative. Four centres is a demonstration; the rule is the reason.

### Exercise 1.4 — find the pattern
Look at your four totals. For each, work out how much bigger it is than 70, and compare that to how far the centre was from 9.

Write the rule you've found as one sentence. *(Hint: it involves how many scores there are, and the distance from the average — squared.)*

Then **predict** the total for a centre of 13 using your rule, and only afterwards compute it to check.

### Exercise 1.5 — the other method
Add up the *unsquared* distances (signs dropped) with 9 as the centre, then with 8. Is the total still smallest at 9? What does that tell you about "least squares" versus "least absolute distances" being genuinely different rules?

---

## 3 · R *(20 min — checking, not learning)*

Open the console only once the exercises are done on paper.

```r
x <- c(4, 7, 8, 11, 15)   # c() is R's "combine these into a list"; call the list x

mean(x)                   # the average: 9
x - mean(x)               # each score minus the average
sum(x - mean(x))          # add those up  -> ~0  (see note)
(x - mean(x))^2           # square each one
sum((x - mean(x))^2)      # add the squares -> 70
```

**A note on line 3.** R may print something like `1.776357e-15` instead of a clean `0`. That is *not* a mistake in your reasoning. Computers store decimals with limited precision, so tiny rounding errors accumulate. `1.776357e-15` means 0.000000000000001776 — the true answer is zero.

Now check Exercise 1.3 mechanically:

```r
ss_at <- function(centre) sum((x - centre)^2)   # a reusable recipe

sapply(8:11, ss_at)      # totals for centres 8, 9, 10, 11

# and draw the whole picture
candidates <- seq(7, 11, by = 0.1)
plot(candidates, sapply(candidates, ss_at), type = "l",
     xlab = "candidate centre", ylab = "sum of squared distances")
abline(v = mean(x), lty = 2)   # dashed line at the average
```

Look at that curve: a smooth valley whose lowest point sits exactly at the average.

**That picture is the whole course in one image.** Every model you fit from here on is a search for the bottom of a valley like that one.

---

## 4 · Cards

For Anki, both directions where it makes sense:

- What is a **deviation**? → a score minus the average
- Why does taking the average off every score always add to zero? → the average is the total shared out equally, so subtracting it from every score removes exactly the total
- Two ways to remove the sign of a distance → drop the minus sign (absolute value); square it
- Why square the distances rather than drop their minus signs? → one far-out score dominates the total, which is what a measure of spread should do · it gives a smooth bowl whose lowest point can be calculated · it makes the average the best centre, where dropping signs would make the median best instead
- What is the **sum of squares**? → take each score, subtract the average, square it, add them all up
- What's special about the average, in least-squares terms? → no other centre gives a smaller sum of squared distances
- Say "Σ(x − x̄)²" out loud → "add up: each score minus the average, squared"

---

## Check before Session 2

- [ ] I can say, without looking, why taking the average off every score adds to zero — and why that makes the total useless for measuring spread
- [ ] I computed a sum of squares by hand for two datasets
- [ ] I confirmed no centre gives a smaller total than the average does, and found the rule in 1.4
- [ ] I can say what "least squares" means in one sentence
- [ ] I can read **Σ(x − x̄)²** aloud as an English sentence

**Session 2:** why we divide by *one less than* the number of scores — degrees of freedom, built from scratch.

---

[← Course](../README.md) · [Notation key](../../NOTATION.md) · [Program](../../README.md)
