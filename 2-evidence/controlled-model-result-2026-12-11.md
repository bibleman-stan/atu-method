# Controlled model result against Skousen's lines (wiki lane), 2026-12-11

**Source:** atu-nlp-wiki session, relayed to atu-method 2026-12-11; the wiki's controlled-model provenance note (a file in atu-nlp-wiki, not this repo) (not re-read by atu-method; the figures below are the wiki's). **Status: evidence for Stan's decisions, not a rule change.** Outcome is Skousen's lines only, so it is not independent of his reading.

**Method as relayed:** chapter-clustered, held out by book, Holm correction over 15 classes.

| Result | Classes |
|---|---|
| SUPPORTED | short subject-verb join; w285 purpose join (weak); m107 pure-pair break; the bars (verb to its complement; after *it came to pass*; after AUX, ADP, CCONJ, DET) |
| REVERSED against the rule | w254 opening join (Skousen breaks after a fronted adverbial more than controls predict); m105 long subject; m106 one-member pair join |
| VANISH | w287 *according to* (as ruled by w296 (a)); trailing *because*; *for*-clause |
| IN-SAMPLE ONLY | w265 series; w222 repeated opener |

- Even the supported classes move held-out log-loss by under 0.001 nats.
- Length: the break rate rises to about 8 to 10 words, then levels off; no test is possible at 25.
- Parse export: live v0-cache vs v0-cache-conllu differ in 310 of 8,190 sentences (head, deprel or UPOS; tokens identical; 0 defective trees in either). No g1 to g4 count moves materially (19 of 46 site sets change by at most 9 sites; clause-type odds ratios differ at most 2.2%). The earlier figure of 192 differing sentences is superseded by the wiki's 310; atu-method's own check was readers-bofm's run.

**Inputs for Stan's decisions:** w254 (w294), w243/w242, w265. **Nothing here changes a ruling** (wiki's words). Note for the w212b rebuild: w296 (a) is ruled and stands; this result is the wiki's evidence on it, for Stan.
