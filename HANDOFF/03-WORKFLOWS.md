# Workflows — the recurring operations

---

## 1 · The generative loop *(the core mechanic)*

This is what makes the system adaptive rather than a static syllabus.

```
3 sessions  →  day-7 quiz (UNGRADED)  →  he pastes answers in chat
            →  you score BOTH axes    →  you write next week from the gaps
```

**Score on two axes, always:**
- **By format** — multiple choice, computation, explain-in-words, reading R, notation
- **By topic/module**

The two-axis read is the point. A gap that shows up in *computation* but not in *multiple choice* means something completely different from the reverse, and it changes what next week looks like. This is exactly what the placement exam revealed (verbal formats fine, everything mechanical at zero), and it is why every instrument is multi-format.

**Never write a week before the preceding quiz is in.** If asked to write ahead, note the tension and mark the material provisional.

---

## 2 · Running a sweep *(Arm A, current-papers half)*

```bash
cd "/Users/computer/Documents/Praxis Learning System"
Rscript tools/openalex_sweep.R 2026-08-01     # optional cutoff; defaults to 60 days back
```

Writes `A1-attitudes/sweeps/sweep-<today>.{csv,md}` — a reading list plus an **exclusion log giving a reason for every cull**. On the first run, all 9 culls were supplemental-material stubs or a corrigendum, which would otherwise have polluted the list.

Journals: **JPSP 0022-3514**, **PSPB 0146-1672**. Data source is **OpenAlex** — free, open, no authentication.

### Getting full text
1. Sweep gives DOIs.
2. `mcp__zotero__add_items_by_doi` (leave `auto_attach_pdf: true`) — auto-fetches **open-access** PDFs via Unpaywall.
3. Non-OA: he clicks once with the Zotero Connector using his ordinary institutional access.
4. `mcp__zotero__get_item_fulltext` returns the whole paper. **Verified working** on a 15-page JPSP article.

### Two depths
- **Level A** — abstract only → cards (author · year · venue · finding). Every relevant paper.
- **Level B** — full text → design, N, method, key statistics, theoretical hook, limitation. ~5–8/month.

🚫 **Never scrape publishers, never use his Queen's SSO for automated fetching.** See 04-CONSTRAINTS.

---

## 3 · Pre-registering a graded assessment

Midterms (wk 4) and finals (wk 8) only. Quizzes adapt and are never pre-registered.

```bash
# 1. write it, then:
git add S1-variance-sums-of-squares/assessments/midterm.md
git commit -m "prereg: S1 midterm"
git tag S1-midterm-prereg
git push --follow-tags
# 2. --- he sits it, closed book ---
# 3. commit the response + mark, CITING the prereg commit hash in the message
# 4. append one row to GRADE-LOG.md
```

The tag is what makes a self-marked grade defensible: the questions provably existed before the answers. **A grade with no matching prereg tag is not a valid grade** (`../PROTOCOL.md`).

Grade = midterm 40% + final 60%. 90+ High Distinction · 80–89 Distinction · 70–79 Pass · <70 = not issued, weakest module repeats.

---

## 4 · Cards

Every session ends with a card list. Generate into Anki via the `anki` MCP server. **Both directions** wherever it makes sense (finding→author *and* author→finding) — the reverse direction produced the largest measurable gain during comps prep.

⚠️ **Do not let him trim decks before an assessment.** At comps he cut a 22-card deck to 17 the night before, and the five cut cards were precisely the ones he then missed. Retention is system-controlled, not discretionary.

---

## 5 · Updating the Work App

`~/Desktop/comps-unified/A-integrated/public/index.html` — single-file app. Edit the `RAW` array; each row is:

```
[n, "YYYY-MM-DD", "Day", week, "theme", "mode", read, bank, write, bonus]
```

`mode` is one of `armS` · `armA` · `quiz`. After editing, **syntax-check before handing it over**:

```bash
python3 - <<'PY' > /tmp/check.js
import re; s=open("public/index.html",encoding="utf-8").read()
print("\n;\n".join(re.findall(r'<script(?![^>]*\ssrc=)[^>]*>(.*?)</script>', s, re.S)))
PY
node --check /tmp/check.js
```

Deployment to Netlify is **his** job, not yours — he has said so explicitly.

---

## 6 · Releases and DOIs

Two courses finish together every **Term** (2 months) → one release → one DOI.

```bash
git tag term-01 && git push --follow-tags
```

Six Terms a year → 12 courses → 4 Sets → 1 Great Certificate. Zenodo mints a DOI per *release* (not per folder), so tag by Term, never per course. Zenodo is **not yet connected** — doing so is a one-switch job whenever the first Term completes.
