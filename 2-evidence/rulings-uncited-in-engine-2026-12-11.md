# Wiki rulings with no citation in the engine or scripts, 2026-12-11

Part 3 of the inventory Stan asked for through the wiki (rulings with no implementation at all). **A candidate list, not a verdict.** Method: every w-ruling in the wiki Decision-Log (259 rows) searched for a citation (`w<N>`, any case) in every `.py` under `readers-bofm/5-machinery/`. The scan asserted before reporting that w261, w108 and w163 are found and w9999 is not. 165 are cited; 94 are not. Most of the 94 are process rulings (sources, Zotero, the wiki's own constitution) or the 1830 base-text rulings (w269-w281, not yet built). A citation in a comment does not prove a rule is implemented, and no citation does not prove it is not: the engine also names rules by switch (`SEAM_...`) and by `FW-` tag, so each line below needs a read of the code before it counts.

## Line-rule rulings with no citation (32)

**Ten already have an owed class in `bofm-cleared-switches.json`:** w72 (forced split), w132 (*fall into*), w182 (D4 sister), w184 (*do as* join), w196 (purpose modals), w226 (comma weight), w255 (witnesses), w256 (open relative lean), w260 (required completion), w264 (opening end; five true failures, see the ledger).

**Twenty-two have neither a citation nor a ledger class:** w110, w116, w117, w129, w153, w158, w177, w178, w180, w189, w192, w197, w207, w216, w221, w233, w235 and the verse readings w245-w249. Some will be closed, overtaken or "no code change" (w158 is overtaken; w177 says no code change; w245-w249 are verse readings that live in pins). The rest need either an implementing switch named, or an owed class entered. Next step: readers-bofm reads the code for each of the 22 and answers built / not built / not code.

## Result: readers-bofm's code read of the 22 (seam_sim.py, HEAD faef4a4)

No w-number is cited anywhere in `5-machinery`; the rules are named by switch.

- **Built, live:** w180 (`SEAM_DO_AS`, shipped; its ten-verse extent and Mosiah 12:16 not checked; class W184_DO_AS_JOIN still owed), w221 (D4 (ii), series of three or more), w233 and w235 (`OUTER_ATU`, shipped).
- **Built but off:** w178 = `SEAM_W87B`; on it changes six verses (2 Ne 8:15, 28:4, Jacob 7:9, Alma 31:6, Hel 9:27, Ether 4:12). A ruled join-default is not live.
- **Half built:** w110. `BAR_NAME` is shipped but its kin test exempts only *father* and *mother*. Not built: possessor + capital *Son* / *Child* + name. Moroni 4:3, 5:2, 7:48, 8:3 are joined today and would be allowed, not forced, to break before the name.
- **Not built:** w216 (aim about 7 words; held for w227), w207 (weak comma weight; ledger class W226_COMMA_WEAK_WEIGHT), w116 (waits on w123).
- **Not code:** w245-w249 (six verse readings, all final-pins and matching), w158 (overtaken by w218/w219), w177 (no code change), w153, w129, w189, w117 (withdrawn), w192 and w197 (a test to design).
