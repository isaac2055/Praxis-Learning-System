# Assessment Protocol

The point of this file is to make a self-issued certificate mean something. It cannot borrow institutional authority, so it relies on the one thing self-study can actually offer: **a verifiable record that the assessment existed, fixed and public, before the attempt.**

---

## 1 · Instruments

| Instrument | When | Graded | Purpose |
|---|---|---|---|
| **Placement exam** | before wk 1 | ✗ | Find the floor. Generates the first module. |
| **Weekly quiz** | day 7 of wks 1–3, 5–7 | ✗ | Diagnostic. Generates the next module. |
| **Midterm** | week 4 | ✓ **40%** | Evaluative — modules 1–3 |
| **Final** | week 8 | ✓ **60%** | Evaluative — comprehensive |

**Why quizzes are ungraded:** a graded quiz punishes the honest *"I don't know."* The generative loop depends on accurate reporting of ignorance, so the instrument that measures ignorance must be costless.

---

## 2 · Pre-registration *(graded instruments only)*

Weekly quizzes adapt to the previous week and cannot be pre-registered. Midterms and finals **must** be.

```
1.  write the assessment          →  assessments/midterm.md
2.  git commit                    →  "prereg: S1 midterm"
3.  git tag S1-midterm-prereg     →  immutable pointer
4.  push
        ── sit the assessment, closed-book ──
5.  write the response            →  assessments/midterm-response.md
6.  mark it against the rubric
7.  git commit                    →  cite the prereg commit hash in the message
8.  append one row to GRADE-LOG.md
```

The tag in step 3 is what makes step 6 credible: the questions cannot have been written to fit the answers.

**Optional additional anchor:** register the tagged commit as an OSF component for an independent timestamp and a citable DOI.

---

## 3 · Marking

Grade = **midterm 40% + final 60%.**

| Grade | Standing |
|---|---|
| 90–100 | High Distinction |
| 80–89 | Distinction |
| 70–79 | Pass |
| < 70 | **Not issued** — weakest module repeats, final retaken |

Objective items are marked mechanically. Written items are marked against a rubric published **inside the assessment file itself**, before it is sat.

**Self-marking is disclosed, not hidden.** Where an assessment has been externally marked or co-signed, that is recorded in the grade-log row. Everything else is understood to be self-marked, with the answers public so anyone can check.

---

## 4 · The audit trail

Three things, together, make the record hard to fake:

1. **Commit history** — assessments timestamped before responses exist
2. **Tags** — an immutable pointer to the pre-registered version
3. **[GRADE-LOG.md](GRADE-LOG.md)** — append-only; each row cites the assessment's commit hash

A grade with no matching pre-registration tag is not a valid grade.

---

## 5 · What never enters this repository

- Article PDFs, textbook chapters, or any publisher-copyright material
- Instructor slides, lecture notes, or verbatim syllabi from any course taken
- Institutional examination papers
- Any file copied wholesale from a private research vault

Reading lists and citations are fine — a bibliography is a list of facts. Explanations are written from scratch, in original words.
