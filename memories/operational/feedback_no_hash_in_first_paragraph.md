---
name: feedback_no_hash_in_first_paragraph
description: Keep commit hashes out of the first paragraph of a message to Stan; the stop hook reads a 7-digit hash as a bare count
metadata:
  type: feedback
---

Keep commit hashes (e.g. 3760415, 0657204) out of the first paragraph of any message to Stan. Name the verses or files changed there; put hashes in later paragraphs, or name the record ("gates section 49", "the ledger").

**Why:** the Stop discipline gate's COUNTS-HEADLINE check treats an all-digit hash as a bare integer and blocks the message. It fired three times on 2026-12-07 alone, each time forcing a rewrite.

**How to apply:** when a report's first paragraph would cite a commit, write "recorded in the ledger" or "the record is gates section N" there and move the hash below. Related: [[feedback_concise_cite_and_decide]].
