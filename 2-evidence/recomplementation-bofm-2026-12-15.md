# Recomplementation in the Book of Mormon parse (2026-12-15)

atu-method, at Stan's request ("recomplementation might also be worth trying to identify more broadly across the corpus"), after his reading of Mosiah 4:1: *"And now, it came to pass that when king Benjamin had made an end of speaking the words which had been delivered unto him by the angel of the Lord, that he cast his eyes round about on the multitude"*. He first suspected a scribal correction.

**The pattern.** A complementizer *that*, an intervening adverbial clause or phrase, then *that* again introducing the same clause. "Recomplementation" is atu-method's label for it, not yet grounded; the grounding is the wiki's (asked 2026-12-15).

**Detector.** Parse-based, over readers-bofm `data/parses/v0-cache` (no punctuation read).
- Two *that* marks in one sentence.
- The second heads a clause H; the first marks H, or marks the adverbial that hangs on H (a common misparse).
- An advcl or obl dependent of H starts right after the first *that*.
- Only punctuation lies between that adverbial's end and the second *that*.

**Calibration.** It is calibrated in-script:
- must-find: a planted sentence of the shape, and Mosiah 4:1 itself;
- must-not: a single-*that* frame, and a series *that A, and that B*.

**Recall.** Recall is not measured. A misparse that hangs the second *that* elsewhere is missed. Precision on the list below reads high: every entry has the shape.

**Result.** 44 verses.

The pattern is spread across the narrative books, mostly after *if*, *when* and *after* clauses. So it is a recurrent construction of the text's syntax, not a one-off slip.

**Against the King James Bible** (the wiki's suggestion, 2026-12-15).
- **Method:** one surface pattern for both texts, "that" + adverbial subordinator ... ", that" in one verse. This is a measurement query only; it reads punctuation to find candidates, never as a rule. It is calibrated (must-find Mosiah 4:1; must-not a single "that", and a series).
- **KJV** (MetaV verse text): 8 surface hits in 31,102 verses. Read by hand, about 3 are the construction: Num 5:27 and 2 Chr 22:8 ("it came to pass, that, when Jehu was executing judgment …, that he …"), and probably Gal 2:4. The other five begin a different clause.
- **Book of Mormon:** 54 surface hits in 6,604 verses; the parse detector above confirms 44.
- **Rate per verse:** about 0.1 per 1,000 verses in the KJV against about 7 per 1,000 in the Book of Mormon. This overstates the difference: BoFM verses are longer, and the opening it needs is far more common there.
- **Rate per opportunity** (the wiki's correction, 2026-12-15; the same surface method on both sides). The opportunity is "that" + an adverbial subordinator, with or without a second "that".
  - KJV: 8 of 157 surface (5.1%), about 3 genuine (about 2%).
  - BoFM: 54 of 365 (14.8%).
  - So the Book of Mormon doubles the "that" several times as often per opportunity: about 3 times by surface hits, about 6 by confirmed cases (44/365 = 12.1% [Wilson 9.1–15.8] against 3/157 = 1.9% [0.7–5.5]). With so few KJV cases the ratio could plausibly run from about 2 to about 20 (the wiki's wording, 2026-12-15). Most of the per-verse gap comes from the opening itself: 365 opportunities in a text about a fifth the KJV's size, about 11 times as dense.
- **What it shows:** the KJV has the construction, in the same "it came to pass, that, when …, that" frame, but rarely. The Book of Mormon uses the opening far more and doubles its "that" several times as often. Grounding in historical syntax is still owed (the wiki: not in raw/; nearest are Carmack-2022's archaic pleonastic "that", and repeated "that" in coordinated content clauses, CGEL p.974, Quirk p.964).
- **Witnesses at Mosiah 4:1** (the wiki's witness tooling, yes/no only): the critical edition keeps the second "that". No witness on hand shows a correction; the manuscripts' apparatus is not in raw/.

**Layout.** Under w332 (a) and readers-bofm a93, the fronted clause takes its own line and the resumed *that* opens the main clause's line ("…by the angel of the Lord, / that he cast his eyes"), unless the joined line is exceptionally short.

- 1 Ne 13:28: *that after the book hath gone forth through the hands of the great and abominable church, that there are*
- 3 Ne 4:16: *that if they should cut off the people of Nephi from their lands, and should hem them in on every side, and if they should cut them off from all their*
- 3 Ne 16:4: *that if it so be that my people at Jerusalem, they who have seen me and been with me in my ministry, do not ask the Father in my name, that they may r*
- 3 Ne 23:9: *that at the day that the Father should glorify his name in me that there were*
- 3 Ne 28:2: *that after we have lived unto the age of man, that our ministry, wherein thou hast called us, may have*
- Alma 2:3: *that according to their law that such things must be established*
- Alma 2:35: *that when they had all crossed the river Sidon that the Lamanites and the Amlicites began*
- Alma 3:20: *that not many days after the battle which was fought in the land of Zarahemla, by the Lamanites and the Amlicites, that there was*
- Alma 9:23: *that if this be the case, that if they should fall into transgression, it would be far more tolerable*
- Alma 9:24: *that if ye will rebel against him that ye shall utterly be destroyed*
- Alma 10:22: *that if it were not for the prayers of the righteous, who are now in the land, that ye would even now be visited*
- Alma 20:1: *that when they had established a church in that land, that king Lamoni desired*
- Alma 20:19: *that if I should slay my son, that I should shed*
- Alma 23:4: *that when the king had sent forth this proclamation, that Aaron and his brethren went*
- Alma 27:16: *that as Ammon was going forth into the land, that he and his brethren met*
- Alma 31:36: *that when Alma had said these words, that he clapped*
- Alma 43:10: *that if they should fall into the hands of the Lamanites, that whosoever should worship God in spirit and in truth, the true and the living God, the L*
- Alma 45:23: *that after Helaman and his brethren had appointed priests and teachers over the churches that there arose*
- Alma 46:5: *that if they would support him and establish him to be their king that he would make*
- Alma 47:13: *that when Lehonti had come down with his guards to Amalickiah, that Amalickiah desired*
- Alma 50:37: *that in the same year that the people of Nephi had peace restored unto them, that Nephihah, the second chief judge, died*
- Alma 57:1: *that if I would deliver up those prisoners of war whom we had taken that he would deliver*
- Alma 58:14: *that on the morrow, that when the Lamanites saw that we were in the borders by the wilderness which was near the city, that they sent*
- Enos 1:13: *that if it should so be, that my people, the Nephites, should fall into transgression, and by any means be destroyed, and the Lamanites should not be *
- Ether 12:35: *that if the Gentiles have not charity, because of our weakness, that thou wilt prove*
- Ether 15:5: *that if he would give himself up, that he might slay*
- Ether 15:31: *that after he had smitten off the head of Shiz, that Shiz raised*
- Hel 1:18: *that because of so much contention and so much difficulty in the government, that they had not kept*
- Hel 6:15: *that in the same year, that his son, who had been appointed by the people in his stead, was also murdered*
- Hel 14:27: *that while the thunder and the lightning lasted, and the tempest, that these things should be*
- Jacob 3:8: *that unless ye shall repent of your sins that their skins will be whiter*
- Jacob 6:9: *that if ye will do these things, that the power of the redemption and the resurrection, which is in Christ, will bring*
- Moro 10:3: *that when ye shall read these things, if it be wisdom in God that ye should read them, that ye would remember*
- Mosiah 1:13: *that if this highly favored people of the Lord should fall into transgression, and become a wicked and an adulterous people, that the Lord will delive*
- Mosiah 4:1: *that when king Benjamin had made an end of speaking the words which had been delivered unto him by the angel of the Lord, that he cast*
- Mosiah 7:18: *that when they had gathered themselves together that he spake*
- Mosiah 8:4: *that after he had done all this, that king Limhi dismissed*
- Mosiah 12:1: *that after the space of two years that Abinadi came*
- Mosiah 13:25: *that after Abinadi had made an end of these sayings that he said*
- Mosiah 17:1: *that when Abinadi had finished these sayings, that the king commanded*
- Mosiah 19:24: *that after they had ended the ceremony, that they returned*
- Mosiah 20:9: *that when the Lamanites had come up, that the people of Limhi began*
- Mosiah 23:36: *that if they would show them the way which led to the land of Nephi that they would grant*
- Mosiah 25:17: *that after Alma had taught the people many things, and had made an end of speaking to them, that king Limhi was desirous*
