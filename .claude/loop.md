FINISHED (Dec 10): the editorial run is over (handofff.md, "Next (editorial pass): done"). Do not run this loop unless Ganesh starts a new pass. Second Serve editorial run: do exactly 1 chapter, then schedule the next iteration.

1. Follow planning/automation/RUN.md (read it in the first iteration and after any compaction; it extends planning/editorial/ and wins where they differ). planning/editorial/EDITORIAL_REVISION_PROMPT.md is binding; read it in full in the first iteration.
2. Run steps 1 to 8 of "One chapter per iteration" for the next chapter in planning/editorial/STATE.md: fresh maker agent, separate report-only checker agent, replace on APPROVE, SPLITS.md row, commit "Ch N done: ...", push, notify.
3. End with one line: "Ch N done · <word delta> · attempts n/3 · next: ch M".
4. If paused: yes is set in STATE.md, or every row 1 to 52 is done or escalated, or git push failed 4 times, stop the loop and list escalated chapters and open flags.
5. Otherwise schedule the next iteration about 5 minutes out (longer if a usage limit is close).
