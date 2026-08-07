# S1 Placement Exam

**44 items · 8 formats · ungraded · sat 2026-08-05**

Ungraded by design. Its job is to find the floor and write the first module — not to produce a score. Results: [placement-exam-response.md](placement-exam-response.md).

**Why eight formats.** Format is diagnostic in its own right. The same underlying knowledge can be present in one format and absent in another, so every item is tagged on two axes — **format** (Parts I–VIII) and **target module** (W1–W7) — and scoring reports both.

**Conditions:** ~2.5–3 hrs · no notes, no console, no internet · calculator permitted for arithmetic.
**"I don't know" is a correct answer.** A blank is clean signal; a guess is noise that teaches the wrong week.

---

## PART I — MULTIPLE CHOICE *(16)*

1. Sample variance divides by *n* − 1 because: (a) it is more conservative (b) the mean was estimated from these same data, so deviations are constrained to sum to zero (c) samples are smaller than populations (d) it corrects skew **(W1)**
2. SS_total equals: (a) Σ(x − x̄) (b) Σ(x − x̄)² (c) Σ(x − x̄)²/n (d) Σx² **(W1)**
3. Multiply every score by 3. Variance is: (a) unchanged (b) ×3 (c) ×9 (d) ×√3 **(W1)**
4. Add 10 to every score. This changes: (a) the mean only (b) the variance only (c) both (d) neither **(W1)**
5. If *r* = .60, variance in Y accounted for by X is: (a) .60 (b) .36 (c) .77 (d) .30 **(W2)**
6. MS_within estimates: (a) the IV's effect (b) error variance only (c) error + treatment variance (d) total variance **(W3)**
7. MS_between estimates error variance *alone* when: (a) H₀ is true (b) H₀ is false (c) always (d) never **(W3)**
8. F ≈ 1.00 indicates: (a) a large effect (b) between ≈ within variance (c) a computational error (d) perfect fit **(W3)**
9. Which effect size is positively biased? (a) ω² (b) η² (c) both (d) neither **(W3)**
10. Type I, II and III SS agree when: (a) the design is balanced (b) N is large (c) there is no interaction (d) never **(W5)**
11. Type III SS tests a main effect adjusting for: (a) nothing (b) all other terms including interactions (c) only terms not containing it (d) terms entered before it **(W5)**
12. With dummy coding (control = reference), the intercept is: (a) the grand mean (b) the control mean (c) zero (d) the treatment mean **(W6)**
13. With effect coding, the intercept is: (a) the control mean (b) the unweighted grand mean (c) zero (d) the largest group mean **(W6)**
14. A semipartial correlation for X₁ removes X₂'s variance from: (a) both X₁ and Y (b) X₁ only (c) Y only (d) neither **(W7)**
15. Severe multicollinearity primarily inflates: (a) R² (b) coefficient standard errors (c) the omnibus F (d) residual df **(W7)**
16. A logistic coefficient *b* = 0 gives an odds ratio of: (a) 0 (b) 1 (c) −1 (d) undefined **(W7)**

## PART II — COMPUTATION *(6 · show work)*

> **Data for 17–21 — Group A:** 3, 5, 7 **Group B:** 6, 8, 10

17. Sample variance and SD of Group A alone. **(W1)**
18. SS_total, SS_between, SS_within; show the partition holds. **(W1–2)**
19. df_between, df_within, MS_between, MS_within, F. **(W3)**
20. η², and what it means here. **(W3)**
21. Cohen's *d* for A vs B. **(W3)**
22. A logistic regression gives *b* = 1.10. Convert to an odds ratio and interpret in one sentence. **(W7)**

## PART III — OUTPUT INTERPRETATION *(3)*

23. A regression row reads *b* = −0.85 · SE = 0.34 · *t* = −2.50 · *p* = .014. Interpret all four; give the approximate 95% CI. **(W7)**
24. Complete: Between SS = 48, df = 3; Within SS = 120, df = 40. Give MS, F, totals, and your conclusion. **(W3)**
25. From 24, compute η² and comment on size relative to significance. **(W3)**

## PART IV — R CODE *(5 · read, don't run)*

26. What does `var(c(3, 5, 7))` return? **(W1)**
27. `aov(y ~ a * b)` vs `lm(y ~ a * b)` — what does each give, and when do they diverge? **(W5–6)**
28. For `car::Anova(m, type = 3)` to be correct, what must be set beforehand, and what silently breaks otherwise? **(W5)**
29. In plain English, what is fixed and what is random in `lmer(mood ~ stress + (1 + stress | id), data = d)`? **(preview)**
30. Find the error: `glm(complied ~ anxiety, family = gaussian, data = d)` where `complied` is 0/1. **(W7)**

## PART V — MATCHING *(2)*

31. Match each to **what it does *not* tell you**: `p-value · confidence interval · Cohen's d · power · R² · VIF` — (i) practical importance (ii) probability the hypothesis is true (iii) that *this* interval contains the truth (iv) whether a given significant result is real (v) correct model specification (vi) causal relation among predictors **(W7)**
32. Match design → analysis: `(a) 6 mood reports/day × 10 days · (b) binary outcome, continuous predictor · (c) X and Y at 2 waves, reciprocal causation · (d) trajectories over 4 waves · (e) unbalanced 2×2 · (f) 12 items on 3 hypothesised factors` — multilevel model · logistic regression · CLPM (→ RI-CLPM) · latent growth model · factorial ANOVA w/ Type III · CFA **(preview)**

## PART VI — SHORT ANSWER *(6)*

33. Why must SS_total = SS_model + SS_residual? Explain the logic, not the formula. **(W2)**
34. Distinguish η², partial η², ω². **(W3)**
35. What *is* a degree of freedom? Answer without saying "n minus one." **(W1)**
36. Why does an unbalanced design make Type I ≠ Type III? **(W5)**
37. In what precise sense is ANOVA a special case of regression? **(W6)**
38. Define homoscedasticity; state what becomes untrustworthy when it fails. **(W7)**

## PART VII — DESIGN ROUTING *(4 · name the analysis and why the simpler option fails)*

39. 40 participants, 6 mood reports/day for 10 days; does daily stress predict same-day mood?
40. X and Y at two waves, reciprocal causation. Name the model, its central limitation, and the modern variant that addresses it.
41. A 2 × 2 fully between-subjects experiment, continuous DV, unequal cell *n*s.
42. Binary outcome, one continuous predictor, one moderator. What is the notorious interpretive trap?

## PART VIII — SHORT ESSAY *(2 · ~150 words)*

43. Explain to a first-year graduate student why the *F* test is best understood as a ratio of **two estimates of the same quantity** when the null is true — and what changes when it is false.
44. A colleague reports a significant main effect from an unbalanced factorial ANOVA without specifying the SS type. Why does that matter, what would you ask, and what might change?

---

[← S1](../README.md) · [Protocol](../../PROTOCOL.md)
