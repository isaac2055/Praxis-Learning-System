# Hard Constraints

Breaking any of these causes real damage — legal, institutional, or to the learner's academic standing. They are not stylistic.

---

## 🚫 Never publish

This repo is **public**. The following must never enter it:

| Never | Why |
|---|---|
| **The 21 real Queen's comprehensive exams (2002–2025)** in `Research Brain/Learning/Comps Exams/Past Exams/` | Department copyright **and** an exam-security problem — future candidates sit those papers |
| Journal article PDFs, scanned book chapters | Publisher copyright |
| Instructor slides, lecture notes, verbatim syllabi | Instructor copyright |
| Exam items from any Queen's course | Copyright + security |
| Participant data of any kind | Ethics |

**Fine to publish:** his own explanations in his own words, assessments written for this program, worked solutions, R code, reading lists and citations (a bibliography is a list of facts), and the generated comps *mocks* and model answers.

**The legal line:** copyright protects **expression, not ideas**. Explaining why variance divides by *n*−1 in original words infringes nobody. "It's more advanced and personalized" is *not* the test — the test is whether you reproduce someone's protected expression.

The repo lives **outside** the vaults precisely so vault content cannot leak by accident; `.gitignore` blocks `*.pdf`, `*.docx`, and mirrored vault directories as a second layer. Keep both layers.

---

## 🚫 Never touch credentials

- **Never request, store, or use his Queen's password** for anything.
- **Never run automated/bulk downloads against APA or SAGE platforms using institutional access.** Their licences forbid systematic downloading, and detection suspends access **for the entire university**, not just him.
- The approved pipeline (OpenAlex → Zotero → one manual Connector click) exists specifically to avoid this. It needs no credentials at all.
- A sanctioned alternative exists if bulk access is ever wanted: ask the Queen's library about a **TDM (text and data mining) agreement** with SAGE and APA. That is the legitimate route.

⚠️ Historical note: API tokens were once pasted into chat (Netlify, OpenAI, Anthropic). If any still work, they should be rotated. Do not echo any token value.

---

## ⚖️ Honesty constraints on the credential

The certificates are **self-issued**. That is fine, and the system is designed around making it *verifiable* and *auditable* rather than pretending it is *authoritative*.

- Frame on a CV as **documented continuing education**, never as a credential.
- **Never use institution-implying words** — "Academy", "Institute", "College", "University". Several are legally restricted in Ontario. The name is **Praxis Learning System**, deliberately.
- Self-marking is **disclosed, not hidden** — that disclosure is what makes it credible.
- Badges verify *issuance*, not *assessment*. A badge proves PLS issued it; PLS is him. Say so plainly rather than letting the ambiguity do work.
- The honest headline, which he accepts: **for post-doc purposes the artifact beats the badge.** A public, worked statistics curriculum with solutions is a portfolio piece and evidence of teaching capability. Nobody will ask to see a Course Certificate.

---

## 🧭 Working constraints

- **Verify, don't recall.** Check the file before asserting a fact about this setup. Paths moved once already (see 02-STATE) and stale notes caused real confusion.
- **The record is markdown in git.** Databases and caches are rebuildable derivatives. Nothing that cannot survive `git clone` may hold unique state.
- **Never restructure a vault you don't own.** The Research and Empirical Brains are his; other agents write to their own concurrently.
- **Don't write ahead of the quizzes.** If asked, say so once, then do it and mark the material provisional — the learner's call, but flag the tension.
