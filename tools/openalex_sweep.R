#!/usr/bin/env Rscript
# ─────────────────────────────────────────────────────────────────────────────
# openalex_sweep.R — the Arm A "current papers" pipeline
#
# Pulls every article published in the target journals since a cutoff date,
# culls non-articles with a logged reason, and writes:
#   • sweeps/sweep-<date>.csv   machine-readable
#   • sweeps/sweep-<date>.md    reading list + exclusion log
#
# Uses OpenAlex only: free, open, no authentication, no publisher terms to
# violate. Full text (where needed) is fetched separately through Zotero —
# open access automatically, everything else by one manual Connector click.
# NOTHING here scrapes a publisher or uses institutional credentials.
#
# Usage:  Rscript tools/openalex_sweep.R [YYYY-MM-DD]
# ─────────────────────────────────────────────────────────────────────────────

suppressMessages({ library(httr); library(jsonlite) })

MAILTO   <- "isaac2055@gmail.com"          # polite pool: faster, higher limits
JOURNALS <- c(JPSP = "0022-3514", PSPB = "0146-1672")

args  <- commandArgs(trailingOnly = TRUE)
SINCE <- if (length(args)) args[1] else format(Sys.Date() - 60, "%Y-%m-%d")

# Titles matching these are not articles. Every cull is logged with its reason.
EXCLUDE <- list(
  list(pat = "^supplemental material", why = "supplemental material, not an article"),
  list(pat = "^correction to",         why = "correction notice"),
  list(pat = "^corrigendum",           why = "corrigendum"),
  list(pat = "^erratum",               why = "erratum"),
  list(pat = "^retraction",            why = "retraction notice"),
  list(pat = "^editorial",             why = "editorial")
)

# OpenAlex compresses abstracts to a word -> positions map; rebuild the text.
rebuild_abstract <- function(inv) {
  if (is.null(inv) || !length(inv)) return("")
  pos <- unlist(inv); words <- rep(names(inv), lengths(inv))
  paste(words[order(pos)], collapse = " ")
}

fetch_journal <- function(issn) {
  url <- sprintf(paste0("https://api.openalex.org/works?filter=",
                        "primary_location.source.issn:%s,from_publication_date:%s",
                        "&per-page=200&sort=publication_date:desc&mailto=%s"),
                 issn, SINCE, MAILTO)
  r <- GET(url, timeout(60))
  stop_for_status(r)
  fromJSON(content(r, "text", encoding = "UTF-8"), simplifyVector = FALSE)$results
}

kept <- list(); culled <- list()

for (nm in names(JOURNALS)) {
  message(sprintf("Fetching %s since %s ...", nm, SINCE))
  for (w in fetch_journal(JOURNALS[[nm]])) {
    title <- trimws(w$title %||% "")
    if (!nzchar(title)) next

    why <- NULL
    for (e in EXCLUDE) if (grepl(e$pat, title, ignore.case = TRUE)) { why <- e$why; break }

    rec <- list(
      journal  = nm,
      date     = w$publication_date %||% NA,
      authors  = paste(vapply(w$authorships, function(a) a$author$display_name, ""),
                       collapse = "; "),
      title    = title,
      doi      = sub("https://doi.org/", "", w$doi %||% ""),
      oa       = isTRUE(w$open_access$is_oa),
      abstract = rebuild_abstract(w$abstract_inverted_index)
    )
    if (is.null(why)) kept[[length(kept) + 1]] <- rec
    else culled[[length(culled) + 1]] <- c(rec, list(reason = why))
  }
  Sys.sleep(1)
}

`%||%` <- function(a, b) if (is.null(a)) b else a

df <- do.call(rbind, lapply(kept, as.data.frame, stringsAsFactors = FALSE))
dir.create("A1-attitudes/sweeps", recursive = TRUE, showWarnings = FALSE)
stamp <- format(Sys.Date(), "%Y-%m-%d")
write.csv(df, sprintf("A1-attitudes/sweeps/sweep-%s.csv", stamp), row.names = FALSE)

# ── markdown reading list + exclusion log ───────────────────────────────────
md <- c(sprintf("# Sweep — %s", stamp),
        sprintf("\nWindow: **%s → today** · Journals: %s",
                SINCE, paste(names(JOURNALS), collapse = ", ")),
        sprintf("\n**Kept %d · Culled %d · Open access %d**\n",
                length(kept), length(culled), sum(vapply(kept, function(k) k$oa, TRUE))),
        "## Reading list\n",
        "| Journal | Date | First author | Title | OA |",
        "|---|---|---|---|---|")
for (k in kept) {
  first <- sub(";.*", "", k$authors)
  md <- c(md, sprintf("| %s | %s | %s | %s | %s |", k$journal, k$date, first,
                      k$title, if (k$oa) "✅" else ""))
}
md <- c(md, "\n## Exclusion log\n",
        "*Every excluded item, with its reason — audit these.*\n",
        "| Title | Reason |", "|---|---|")
for (c_ in culled) md <- c(md, sprintf("| %s | %s |", c_$title, c_$reason))

writeLines(md, sprintf("A1-attitudes/sweeps/sweep-%s.md", stamp))
message(sprintf("Done. Kept %d, culled %d.", length(kept), length(culled)))
