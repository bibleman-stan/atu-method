# Retired and amended rulings: what the default build still does, 2026-12-11

Part 2 of the inventory Stan asked for through the wiki. Six agents (one per slice of the 75 wiki rulings whose row amends, narrows, replaces, overtakes or retires an earlier rule) read the readers-bofm engine and each pasted code lines; all passed a must-find check first (SEAM_MOTREF_RETIRED at seam_sim.py:7147). **Static reads, nothing run, and the working tree, not HEAD (uncommitted edits exist).** "Default" = seam_sim.py as shipped plus `edition-flags.json` (its flags are applied first; its retired list is now constants). Where the reports disagree, the row says so. Probes are still owed for every "still default" line before a switch is turned on.

## The retirement is live

w37 (S-g), w47, w96, w101, w106, w134, w136, w137, w162, w163 (SEAM_MOTREF_RETIRED), w176 (only through edition-flags), w181, w182 (switch on; nested-pair exclusion not traced), w190, w194 (pin).

## Live only as a publish-time step (the bare seam_sim build still runs the old behavior)

w205, w208 (the engine's m105 bar still stands; 17 verses override it), w215 (an addition), w218/w158, w222, w225, w240.

## The old behavior is still the default (the retirement or amendment is not live)

- **Behind a switch that is off:** w86 (SEAM_PART_CONJ), w143 and w159 (SEAM_W143), w148 and w152 (SEAM_W130, the w163 half is live), w178 and w87 (b) (SEAM_W87B), w144 (SEAM_W144), w66 (1) and w57 (d) (SEAM_W57D; blocked), w77 (SEAM_W48_NP rejected), w81 (inert inside SEAM_W79), w84 (W84_PARTS = poss only), w67 R7 (motion list still runs), w207 (SEAM_W47_COMMA off), w267 (SEAM_REL_WHICHNOUN: off in HEAD, on only in an uncommitted flag).
- **Not built at all:** w90, w91, w180/w184 (the DO_AS bar still stands, no length-weighted join), w201/w204, w216, w236 (cannot tell), w259 (the old w135 (c) runs), w261 and w263 (the m107 split is default; the joins live in pins and the read-only reach script), w88's sentential-relative cue, w110's Son/Child extension, w183 for *since*, w280 (the departure list belongs to the 1830 rebuild).
- **Cannot tell by static read:** w66 (2) (the generator's R21 own-line rule), w117 (Jarom 1:14), w183's aside lift, w67's R15/R17/R19/R22.
- **Reports disagree, needs a probe:** w233 and w235 (OUTER_ATU: two reads say the old completeness test is what runs; readers-bofm's earlier read called it built).
- **Never built, withdrawn:** w211, w253 (w254).

## Not engine rulings

w3, w8, w26, w27, w35, w42, w65, w68, w92, w113, w228, w269, w270, w272, and w66 (3)-(7).

## Next

readers-bofm probes each "still default" switch (its reach-mode run, in progress) and reports published verses changed. Per Stan's principle (wiki session, 2026-12-11), each ruled retirement or amendment still unapplied goes default-on, with every verse whose line changes held at its published line and listed with a reason, as w163 did. Nothing publishes without the two-lens gate.
