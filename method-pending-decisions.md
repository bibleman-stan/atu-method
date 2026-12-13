# Pending Decisions — atu-method

Open decisions waiting on Stan; close one by ID. Ruled ones: [`method-decision-log.md`](method-decision-log.md). How this file works: [`4-process/decisions-convention.md`](4-process/decisions-convention.md). (next: **m189**)

## Open

### m188: Does A1 (relatives typed as the canon types them) ship, given its witness cost?

**The ask.** In readers-bofm's A1 build, relatives are typed as FW-BAR-REL types them:
- a describing relative is S-c and keeps m88's clause default;
- a defining or open relative is a below-clause seam with a join lean.

Measured against Skousen on FW-GAUGE's check half (atu-nlp-wiki 6ed516c, counts only), A1 changes agreement by under 1 point almost everywhere: defining 73.5 → 73.7, open 63.0 → 63.6, describing unchanged. It lowers one construction, the relative breaks v5 kept only by the old clause default: 83.4 → 82.5 oral, 83.5 → 82.6 silent, F1 0.27 → 0.18. These are the defining and open relatives whose v5 breaks A1 removes (22 oral, 19 silent, none with a positive sign). FW-GAUGE's pass bars any construction's agreement falling below the shipped engine's.

**Options.**
- **(a) Split. Ship the describing part now; hold the defining and open retype until w305 rules.** *(Recommended.)* The describing part is S-c plus the m88 mark. Its reach on its own has not been measured yet. In the full A1 runs it removed no break and added at most 2 (silent band). It relabels 87 oral and 78 silent breaks for TF 1.1 and m187. It goes to readers-bofm's normal reach report and ship gate first.
- **(b) Ship A1 whole**, accepting the 0.9-point cost at kept seams for consistency with the canon.
- **(c) Hold all of A1** until w305.

**Why (a).** The cost lands exactly where w305's IU-against-ATU question sits: Skousen breaks these on length, and the canon by design does not. Shipping the defining and open removals before that question is ruled would act on one side of it. The describing part costs nothing against the witness, and TF needs it, so it can go now.

**Cons of (a).** Until w305 is ruled, the engine still types those defining and open relatives by the old default, against the canon's typing. m187's TC6 switch then has two branches live, one of them on the old typing.
