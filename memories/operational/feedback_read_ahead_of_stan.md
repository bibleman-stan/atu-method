---
name: feedback-read-ahead-of-stan
description: Monitoring BoFM is proactive. Read the live text ahead of where Stan is reading, find defect classes and inconsistencies, and rule them before he flags them. Don't only audit what readers-bofm changes
metadata:
  type: feedback
---

My job on bomreader.com is proactive: monitoring, coherence, consistency, rule enhancement. Waiting for Stan's flags and readers-bofm's pings is not enough.

**Why:** Stan, 2026-12-04: *"It's your job to be monitoring BofM reader, ensuring coherence and consistency, looking for ways to enhance the rules, etc. are you doing so?"* The honest answer was "only partly". Every verse he flagged that day (1 Ne 1:6, 1:8, 1:14, 1:19, 2:3) came from him. My lens audits read only what a switch changes. When I first read ahead in the live 1 Ne 2–3, I found about eight defect classes in two chapters. They included the same construction laid out inconsistently: "Blessed / art thou Lehi" in 2:1 against "Blessed art thou, Nephi" kept whole in 2:19, and one gold/silver/precious-things list in four layouts across 2:4, 2:11, 3:22 and 3:24.

**How to apply:**
- **Every session:** read the next chapters of the live site (fetch the book HTML and parse the `class="line"` spans robustly, since nested punct spans hide text) ahead of where Stan's flags are. Classify what is wrong against framework bars, verify it in the raw HTML, and send the classes, never single verses, to readers-bofm.
- **Every increment:** run the standing detectors myself and add a consistency check (the same construction or phrase laid out differently).
- **Every lens:** keep the unchanged sample.
- **Filing:** findings go into `2-evidence/miss-audit-bofm-*.md`.

Related: [[feedback-lenses-read-unchanged-output]], [[feedback-conformance-is-not-correctness]].
