# Publishing notes: Webnovel parts and Patreon advance chapters

Superseded (Dec 12): the Webnovel split now lives in planning/publishing/tools/webnovel_map.tsv and webnovel.py, and SPLITS.md is history. Written Dec 4, 2026. Ganesh's plan then: each chapter goes on Webnovel as Part 1 and Part 2; paying Patreon members read ahead.

## Split points (the run records them, Ganesh decides)

After a chapter is done, the run adds a row to `planning/publishing/SPLITS.md`:

`| Ch | Title | Split after (first 8 words of the last paragraph of Part 1) | Part 1 words | Part 2 words | Why here |`

How the split is chosen:
- Prefer a `---` scene break between 40% and 60% of the chapter.
- Part 1 must end on something a reader wants answered (a question, a serve about to go up, a door opening). Part 2 must open cleanly.
- If no scene break fits, pick a paragraph break and say so in "Why here". Never change prose to make a split work.
- Titles: `Ch N: <title> (Part 1)` and `(Part 2)`.

## Things to sort out before the first paid chapter

1. **Strip the Continuity blocks.** Every chapter in `arc*.md` ends with a `**Continuity (ch N)**` block of notes. Remove it before publishing.
2. **Webnovel exclusivity vs Patreon.** Webnovel's exclusive contract bars publishing the same work anywhere else, and it grants Webnovel a worldwide, perpetual licence plus "fan works" rights ([NovelDay](https://novelday.net/blog/webnovel-contract-what-you-lose-before-you-sign), [Writer Beware](https://writerbeware.blog/2023/01/20/bad-contract-alert-webnovel/)). Advance chapters on Patreon would breach an exclusive contract. Read the actual contract before signing, or stay non-exclusive. Not checked: whether Webnovel lets a fan-fiction work be contracted or paywalled at all. Check that in the author dashboard first.
3. **Fan-fiction IP risk.** Haikyuu!! belongs to Haruichi Furudate and Shueisha. Patreon prohibits infringing others' IP ([guidelines](https://patreon.com/policy/guidelines)) and doesn't mention fan fiction. Charging for a fan work means the rights holder can have it taken down at any time and income can stop overnight. The usual lower-risk setup is early access: Patreon pays for reading sooner, and every chapter goes free later. Keep a copy of everything off-platform.
4. **AI-assistance disclosure.** Several platforms now require it (for example [Royal Road](https://www.royalroad.com/blog/57) and Amazon KDP). Not checked: Webnovel's and Patreon's current rules. Check both before launch.
5. **Release buffer.** 100 parts at 1 a day is about 3.5 months. Arc 4 (ch 53 to 74) isn't written. Decide the cadence (for example 1 part a day on Webnovel, Patreon 10 to 20 parts ahead) and keep the written-and-revised buffer at least the Patreon lead plus 4 weeks. Only publish chapters marked `done` in `planning/editorial/STATE.md`.
6. **Backups.** The work lives on one branch, `claude/ecstatic-sagan-930qnw`. Keep a local clone, tag each finished arc (`git tag arc1-revised`), and keep an export outside GitHub. The old Claude Docs copies listed in `handofff.md` are stale.
