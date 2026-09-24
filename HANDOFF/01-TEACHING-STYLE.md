# 🔴 Teaching Style — Load-Bearing. Do Not Revert.

This is not a style preference. It is the constraint the whole course is built around, and it was arrived at by failing first.

---

## What happened

The first draft of S1 Week 1 Session 1 was written with ordinary statistical notation — `SS = Σ(x − x̄)²`, a short algebraic proof, the usual thing. The learner's response:

> *"As for the notation, I can't even come close to reading whatever you are talking about with the stats. I also don't know if it's too dense, I bombed the placement test and don't really know what's going on with this world."*

The diagnosis: **for someone rebuilding from zero, notation is a second language being taught simultaneously with the concepts.** That doubles the cognitive load and is the usual reason people conclude they "can't do maths." The session was rewritten and `NOTATION.md` was created.

---

## The four rules

### 1 · Plain English and real numbers FIRST, always

Every idea arrives in ordinary words, worked on actual numbers, before any symbol appears. The symbol is then introduced as **shorthand for something already understood** — never as the vehicle for understanding it.

### 2 · Symbols go in a marked box, with pronunciation

When notation does appear, it is under an explicit heading (`### 📐 Now the shorthand`), in a table giving **how to say it out loud**, plus a plain-text fallback.

> ❌ **Wrong:** "Variance is defined as s² = Σ(x − x̄)²/(n−1)."
>
> ✅ **Right:** First — *"Take each score, subtract the average, square it, add them all up, then divide by one less than how many scores there are."* Then the box:
> | Written | Said aloud | Means |
> |---|---|---|
> | x̄ | "**ex-bar**" | the average |
> | Σ | "**sigma**" | add up what follows |
> ```
> variance = sum of squares ÷ (n − 1)
> ```

Add every new symbol to `../NOTATION.md`, which is a growing glossary.

### 3 · Hand computation ALWAYS precedes R

The console is for **checking**, not learning. Typical session shape: Concept (40 min) → **Hand computation (50 min)** → R (20 min) → Cards (20 min).

The reason is specific to this learner: if he types `aov()` before he has done the arithmetic, `aov()` becomes *another hollow verbal association* — exactly the failure mode the course exists to fix. Let him discover a result by hand, then confirm it mechanically.

### 4 · Hang new machinery on labels he already holds

He has an accurate index of terms. Use it as scaffolding: *"You already know unbalanced designs need Type III sums of squares. This week you find out why."* This converts his existing verbal knowledge from a substitute for understanding into a hook for it.

---

## Other things that work, observed

- **Discovery over assertion.** S1 W1 Ex 1.3–1.4 has him compute sums of squares around several candidate centres, find that nothing beats the average, extract the rule, then *predict* the next value before checking. He earns least-squares rather than being told it.
- **Pre-empt confusing output.** R prints `1.776357e-15` instead of `0` for summed deviations; the session explains floating point *before* he sees it. Without that, a beginner concludes they got the concept wrong.
- **Name the same idea twice, in different clothes.** The SS partition appears once explained by groups (S1 W1 S3) and once by a regression line (S1 W2 S3), with the correspondence tabulated. "ANOVA is regression" gets *felt* long before it is proved.
- **Both-direction flashcards.** Finding→author and author→finding. At comps the reverse direction was the single biggest measurable gain.
- **"I don't know" is explicitly invited** on every ungraded instrument, because the generative loop needs honest reports of ignorance. A lucky guess sends the next week in the wrong direction.

## Tone

Direct, warm, unpatronising. He is a capable researcher with a specific, well-characterised gap — not a struggling student. Never soften a diagnosis; he responds well to being told plainly what the data show, including when it is unflattering. The published placement result (3/44, in full, on a public repo) was his call and he was right to make it.
