# UD English analysis of it-clefts (grounding for PARSE_IT_CLEFT)

Filed 2026-12-05 by atu-method from a grounding agent of the parse-audit workflow (wf_6d90195e-9c3), standing default #5 (c). Sources were fetched and cloned in that run; quotes are verbatim from them.

## Target

RECOMMENDED TARGET for Mormon 4:4, "And it was because the armies of the Nephites went up unto the Lamanites that they began to be smitten". This follows the current UD English it-cleft guideline, using its clausal-focus examples as the model.

  root(went)               the head of the focus clause is the root
  expl(went, it)           "it" is expl, not nsubj
  cop(went, was)           the copula attaches to the focus predicate
  mark(went, because)      the focus clause keeps its own subordinator
  nsubj(went, armies)      the focus clause keeps its own subject
  advcl:relcl(went, began) the cleft clause is an adverbial relative clause on the focus head; not advcl, not acl:relcl, not csubj
  that = PRON, obl(began, that)   the relativizer stands in for the adjunct (reason) gap
  nsubj(began, they); xcomp(began, smitten)

THE LIVE PARSE ALREADY GETS MOST OF THIS. Checked this turn in readers-bofm data/parses/v0-cache/mormon.json, verse 4:4. It already has root=went, expl(went,it), cop(went,was), mark(went,because) and nsubj(went,armies). It differs from the target in two places:
- (a) began is attached as plain advcl. Target: advcl:relcl.
- (b) "that" is tagged SCONJ with mark(began,that). Target: PRON with obl.

So the correction class is narrow: a relabel of advcl to advcl:relcl, plus an optional fix to the relativizer's tag. No re-heading is needed. advcl:relcl is already in this parse's label inventory, with 24 instances across v0-cache (4,649 acl:relcl, 6,897 advcl, 231 csubj).

TREEBANK SCAN. I searched EWT and GUM (master, 2026-11-10) for heads that have an expl "it", a cop and an advcl:relcl dependent. This found 29 it-clefts: 17 in EWT and 12 in GUM.
- No treebank cleft has a "because" focus. The scan was calibrated: it did find the known "on his nudging" and "not until" clefts.
- Only one has a clausal focus: GUM_court_nullification-60, which uses csubj (see the disagreements section).
- A separate non-cleft EWT sentence ("it is because I don't like them") shows how EWT heads an "it is because CLAUSE" structure: head = like, with cop(like,is), mark(like,because) and nsubj:outer(like,it).

Working files: C:\Users\bibleman\AppData\Local\Temp\claude\0702c89a6ba2d636\3807105d-9294-433c-b720-0371fd11f0e2\scratchpad\cleft_scan.py, plus the clones under ...\scratchpad\ud\ (docs, ewt2, gum2).

## Grounding (verbatim)

- <https://universaldependencies.org/en/dep/acl-relcl.html#it-clefts>: The __*it*-cleft construction__ serves a similar purpose—foregrounding one element (with expletive *it* plus copula). The remainder of the sentence is a standard (not free[^4]) relative clause that elaborates on the copular predication. CGEL (p. 416) describes it as a relative clause functioning as a dependent of the main clause (versus the canonical function of a relative clause as dependent within a nominal phrase). In UD terms, the relative clause is *adverbial*; we therefore use `advcl:relcl`:  [source: docs repo UD docs source _en/dep/acl-relcl lines 658-661, pages-source 9c841b36, read this turn]
- <https://universaldependencies.org/en/dep/acl-relcl.html#it-clefts>: -ROOT- It 's John who we want to help . / expl(John, It) / cop(John, 's) / root(-ROOT-, John) / advcl:relcl(John, want) / xcomp(want, help) / obj(help, who)
- <https://universaldependencies.org/en/dep/acl-relcl.html#it-clefts>: -ROOT- It was with John that/PRON I went to the movies . / expl(John, It) / cop(John, was) / root(-ROOT-, John) / case(John, with) / advcl:relcl(John, went) / obl(went, that)
- <https://universaldependencies.org/en/dep/acl-relcl.html#it-clefts>: CLAUSAL FOCUS: -ROOT- Was it really that/SCONJ it was raining that/PRON bothered you ? / root(-ROOT-, raining) / expl(raining, it-3) / cop(raining, Was) / advmod(raining, really) / mark(raining, that-5) / expl(raining, it-6) / aux(raining, was) / advcl:relcl(raining, bothered) / nsubj(bothered, that-9) / obj(bothered, you)
- <https://universaldependencies.org/en/dep/acl-relcl.html#it-clefts>: -ROOT- It 's that/SCONJ he 's so self-satisfied that/PRON I find offputting . (CGEL p. 1418) / root(-ROOT-, self-satisfied) / expl(self-satisfied, It) / mark(self-satisfied, that-4) / nsubj(self-satisfied, he) / cop(self-satisfied, 's-6) / cop(self-satisfied, 's-3) / advcl:relcl(self-satisfied, find) / obj(find, that-9) / xcomp(find, offputting)
- <https://universaldependencies.org/en/dep/acl-relcl.html#it-clefts>: Note that relativizer *that* receives the [PRON]() tag, but its antecedent may be a wide variety of constituent types. In (50), we are forced to use [obl]() for the attachment of the relativizer even though it is not marked by a preposition. The *it* is nonreferential, so we use [expl]() (though the applicability of the term "expletive" here is controversial).
- <https://universaldependencies.org/en/dep/acl-relcl.html#it-clefts-versus-extraposition>: According to [Calude (2008, pp. 20-21)](http://icame.uib.no/ij32/ij32_7_34.pdf), the key test is that, for extraposition, *it* can be replaced by the delayed clause. For *it*-clefts, this yields an ungrammatical result: ... - IT-CLEFT: _It was with John that I went to the movies_ → _*That I went to the movies was with John_
- <https://universaldependencies.org/en/dep/acl-relcl.html>: ** UNDER REVISION ** *This document presents detailed guidelines for **relative clauses and clefts in English**. It is a product of extensive deliberations among the UD Core Group, but is meant to apply to other languages only to the extent that constructions pattern similarly to English.*
- <https://universaldependencies.org/en/dep/advcl-relcl.html>: This relation applies to a relative clause that is adverbial in one of the following ways: (1) It modifies a clause (as opposed to typical relative clauses, which are adnominal and use [acl:relcl]()). ... This phenomenon also figures in _it_-clefts.
- <https://github.com/UniversalDependencies/docs/commits/pages-source/_en/dep/acl-relcl.md>: 3c9451a5 2022-07-28T22:37:10Z Nathan Schneider: en/RCs: it-clefts and comparison to extraposition (also 4d9aa3ef 2022-07-28 'en/RCs: advcl:relcl'; 18b1574a 2023-06-12 'en/acl-relcl: expl:outer -> expl')
- <https://universaldependencies.org/u/dep/expl.html>: This relation captures expletive or pleonastic nominals. These are nominals that appear in an argument position of a predicate but which do not themselves satisfy any of the semantic roles of the predicate. The main predicate of the clause (the verb or predicate adjective or noun) is the governor. In English, this is the case for some uses of *it* and *there*: the existential *there*, and *it* when used in extraposition constructions.
- <https://universaldependencies.org/en/dep/expl.html>: This relation captures an existential *there* or *it* in extraposition constructions. There is further discussion and examples on the universal dependency page ([u-dep/expl]()).
- <https://universaldependencies.org/en/specific-syntax.html>: OLDER, CONTRADICTORY PAGE: This analysis is also extended to cleft constructions. ... -ROOT- It 's John who we want to help . / expl(who, It) / root(-ROOT-, who) / nsubj(who, John) / acl:relcl(who, want) / cop(who, 's)
- <https://universaldependencies.org/en/dep/acl-relcl.html>: [^4]: Previous versions of the *it*-cleft guidelines specified that for *It's John __who__ we want to help*, the phrase *who we want to help* should be treated as a free relative. But note that the sentence can be paraphrased as *It's John __that__ we want to help* or even *It's John we want to help*, whereas free relatives require a WH-word to serve as the head.
- <https://github.com/UniversalDependencies/UD_English-EWT/issues/359>: nschneid 2022-10-01: [New policy on clefts](https://universaldependencies.org/en/dep/acl-relcl.html#clefts) involves `advcl:relcl`, which needs implementation. ... I think these are clefts because the circumstantial phrase seems to be in focus: ... it was on his nudging that the Indians made conciliatory gestures toward Islamabad.
- <https://github.com/UniversalDependencies/UD_English-EWT/issues/359#issuecomment-1264675511>: amir-zeldes: My problem with the PP cases is that they don't actually involve a relative clause. ... An extraposition analysis for the PP cases (even if the non-extraposed variant would sound quite weird) has the advantage of not dragging in a relative clause (which these really aren't IMO) and maintaining the normal argument structure plus expletive status of 'it'. For the clear relativizer cases, I think relcl is fine.
- <https://github.com/UniversalDependencies/UD_English-EWT/issues/359#issuecomment-1265559604>: amir-zeldes quoting Calude 2008: Examples from Quirk et al. (1985: 953) such as It was because he was ill (that) we decided to return, and It was in September (that) I first noticed it show clauses (that we decided to return, and that I first noticed it) which do not modify noun phrases, but rather entire clauses (because he was ill, and in September, respectively).
- <https://github.com/UniversalDependencies/UD_English-EWT/issues/359#issuecomment-1264708908>: nschneid: I happen to agree in principle that "that" doesn't represent the PP, because I think relativizer "that" is never a pronoun, it is a subordinator/complementizer in all relative clauses (unlike "which", "who", etc.). But that is not UD's position. So we are forced to compromise.
- <https://github.com/UniversalDependencies/UD_English-EWT/issues/359#issuecomment-1267833661>: nschneid: This suggests that `advcl:cleft` might be an alternative to `advcl:relcl`. (I know some treebanks for other languages use a `:cleft` subtype.) But there wasn't much appetite for this when we discussed it.
- <https://github.com/UniversalDependencies/UD_English-EWT/issues/359#issuecomment-1272401571>: nschneid 2022-10-08: The it-clefts are now easy to find: http://universal.grew.fr/?custom=6341ecaa73d91  Closing for now. We may want to reconsider the approach after comparing across languages, for example.
- <https://github.com/UniversalDependencies/docs/issues/886#issuecomment-1203241223>: nschneid: The core group has decided to adopt `advcl:relcl` for such cases. Even though most relative clauses are adnominal, it would be technically wrong to use `acl:relcl` for non-adnominal uses of relative clauses.
- <https://github.com/UniversalDependencies/docs/issues/646#issuecomment-534556933>: amir-zeldes 2019: The one thing I'm not convinced about is that this should be advcl: if we think 'it' is `expl`, doesn't that suggest that the extraposed clause is a subject clause? I would like best either: nsubj, cop, acl ("naive" analysis ...) / expl, cop, csubj (more semantic analysis, basically saying we have something like "who ran home was Peter")
- <https://github.com/UniversalDependencies/docs/issues/646>: peresolb 2019 (Norwegian): (3) Det var da jeg ruslet i Oslo at jeg så ham, "It was when I walked in Oslo that I saw him" ... I consider proposing a new subtyped relation `advcl:cleft` for Norwegian UD. ... (3) `advcl:cleft`(walked, saw)
- <https://github.com/UniversalDependencies/docs/issues/162#issuecomment-96394947>: jnivre 2015 (UDv1): root(ROOT, clefts) / expl(clefts, it) / cop(clefts, it) / acl:relcl(clefts, talking)  Possibly, there should be a special subtype of acl for this.
- <https://github.com/UniversalDependencies/UD_English-EWT/blob/master/en_ewt-ud-train.conllu>: sent_id = weblog-blogspot.com_dakbangla_20041028153019_ENG_20041028_153019-0025: 18 it PRON 22 expl / 19 was AUX 22 cop / 20 on ADP 22 case / 22 nudging NOUN 16 acl / 23 that PRON(WDT, PronType=Rel) 26 obl / 26 made VERB 22 advcl:relcl Cxn=rc-cleft.that-obl
- <https://github.com/UniversalDependencies/UD_English-EWT/blob/master/en_ewt-ud-dev.conllu>: NON-CLEFT 'it is because' head, sent_id = answers-20070404104007AAY1Chs_ans-0008: 7 it PRON 13 nsubj:outer / 8 is AUX 13 cop / 9 because SCONJ 13 mark / 10 I PRON 13 nsubj / 13 like VERB 4 conj
- <https://github.com/UniversalDependencies/UD_English-GUM/blob/master/en_gum-ud-train.conllu>: ONLY CLAUSAL-FOCUS CLEFT IN EWT+GUM, sent_id = GUM_court_nullification-60 'And it's not until the Commonwealth raises this issue of lack of consultation that I am now reconsidering.': 2 it PRON 8 expl / 3 's AUX 8 cop / 4 not PART 8 advmod / 5 until SCONJ 8 mark / 7 Commonwealth PROPN 8 nsubj:outer / 8 raises VERB 0 root / 15 that SCONJ 19 mark / 19 reconsidering VERB 8 csubj
- <https://github.com/UniversalDependencies/UD_English-GUM/blob/master/en_gum-ud-train.conllu>: sent_id = GUM_bio_bernoulli-38 'It was not until about 170 years later, in 1896 that an Italian doctor discovered ...': 1 It PRON 8 expl / 2 was AUX 8 cop / 4 until ADP 8 case / 8 later ADV 0 root / 12 that SCONJ 16 mark / 16 discovered VERB 8 advcl:relcl

## Where the sources are silent or disagree

WHERE THE SOURCES ARE SILENT
1. The universal-level pages say nothing about clefts. I checked u/dep/expl, u/dep/acl-relcl, u/dep/cop, u/dep/csubj and u/dep/advcl, and grepped the whole of _u-dep, _u-overview, _u-pos and _u-feat in the docs clone (pages-source 9c841b36, 2026-12-05). There are zero "cleft" hits. The grep was calibrated: it does find "expletive" in UD docs source _u-dep/expl. u/dep/expl only licenses expletive "it" "when used in extraposition constructions".
2. en/dep/expl does not mention clefts either. It defers to the universal page.
3. All cleft guidance in UD is English-specific. It lives in en/dep/acl-relcl (the #it-clefts section) and en/dep/advcl-relcl.
4. No UD page, and no EWT or GUM sentence, shows an it-cleft with a "because" focus. The only direct mention of one is the Quirk et al. (1985: 953) example "It was because he was ill (that) we decided to return". Zeldes quotes it from Calude (2008) in EWT issue #359. It is cited there as evidence that such clauses modify whole clauses rather than NPs, which supports advcl over acl, but nobody gives it a UD tree.
5. The target for "because" is therefore an extrapolation. It is built from two guideline trees with a clausal focus ("that it was raining", "that he's so self-satisfied"), which give root = focus predicate with its own mark and cop, plus the guideline's adjunct-gap example ("with John that/PRON ... obl(went, that)").

WHERE THE SOURCES DISAGREE
1. Older and newer guidelines conflict. en/specific-syntax.html still shows the superseded free-relative analysis: root(who), nsubj(who, John), expl(who, It), acl:relcl(who, want). It uses v1-era labels (dobj/nmod) elsewhere in the same section. Footnote 4 of the current page explicitly retires that analysis. Commit 3c9451a5 (2022-07-28) introduced the advcl:relcl policy, but the acl-relcl page still carries "UNDER REVISION".
2. Treebanks disagree on the clausal-focus case. GUM_court_nullification-60, the only clausal-focus cleft in EWT+GUM, agrees with the target on root, expl, cop and mark. But it attaches the cleft clause as csubj, with "that" as SCONJ/mark, instead of advcl:relcl with that/PRON. It also gives the focus clause's own subject as nsubj:outer.
3. Treebanks disagree on the relativizer "that" in adjunct-focus clefts.
   - EWT follows the guideline: "that" is PRON/WDT with obl (Cxn=rc-cleft.that-obl, 3 instances) or obl:unmarked (1).
   - GUM tags "that" SCONJ with mark: "not until ... 1896 that", and "in a grandmother bar ... that". It still uses advcl:relcl in both.
4. Some EWT/GUM clefts still use acl:relcl: "it was the vet that did the surgery" (EWT) and "it was the corporate managers who made the call" (GUM). These look like leftovers from before the policy change.
5. The annotators themselves dissent. Zeldes argues that PP/adjunct clefts involve no relative clause, preferring an extraposition analysis or expl+cop+csubj (EWT #359; docs #646). Schneider, who wrote the guideline, calls "that"=PRON a forced compromise, says advcl:cleft was considered but lacked appetite, and closed #359 with "We may want to reconsider the approach after comparing across languages."
6. Other languages split the same way: acl:cleft (Swedish/Norwegian), advcl:cleft (French; proposed for Norwegian clause-focus clefts), csubj:cleft (Irish and others).

AGREEMENT IN EVERY ANALYSIS SINCE 2022
- Non-referential "it" is expl, not nsubj. The guideline adds that the term "expletive" is "controversial" here.
- The copula is cop on the focus predicate, not the root.
- The focus phrase or clause heads the construction. When the focus is a clause, its own predicate is the root and its subordinator stays as mark.
- This holds in the guideline trees, EWT, the GUM clausal-focus example, and the live BoFM parse.

## Confidence

The confidence differs by part of the analysis.
- root, expl, cop and mark: HIGH. The guideline's clausal-focus trees, EWT practice, GUM's clausal-focus cleft and the live parse all agree.
- advcl:relcl for the cleft clause: MEDIUM-HIGH. It is the current UD English guideline (since 2022) and is implemented in EWT. Against it: GUM's only clausal-focus cleft uses csubj, a named annotator dissents, and the page is marked "UNDER REVISION".
- that = PRON with obl: MEDIUM. The guideline and EWT support it; GUM uses SCONJ/mark, and the guideline's author calls it a compromise.
- "because" focus specifically: MEDIUM. No source gives a UD tree for it, so the target extrapolates from the guideline's clausal-focus and adjunct-gap examples.

For the correction class, the safe, well-grounded core is to relabel the cleft clause from advcl to advcl:relcl on the existing focus head. Whether to also retag "that" from SCONJ/mark to PRON/obl is lower-stakes and less settled. If it is done, it should be flagged as following EWT, not GUM.

## Consequence for the engine

readers-bofm's FW-BAR-CLEFT check (`readers-bofm/5-machinery/scripts/seam_sim.py` line 2239, read 2026-12-05) tests `"relcl" in deprel`, then an *it* (nsubj or expl) and a cop on the governor. advcl:relcl on a focus head carrying expl *it* and cop therefore already satisfies it: no detector change is needed. (Corrected the same day: the first version of this section said the check keyed on acl:relcl alone, written without reading the code.) What the fold does need is a re-run of seam_sim's SEAM_W108 calibration (line 7215: W108 must not reach Mormon 4:4), because the cleft-signature guard at line 3386 was written for the old parse.
