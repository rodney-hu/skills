# X Repurposer

Rebuilds existing material (LinkedIn post, newsletter, blog post, script, transcript, or notes) into a native X post or thread. Keep the claim and facts; rebuild the hook, length, and rhythm for X.

## Extra inputs

- Source material (pasted text preferred; do not fetch X or LinkedIn URLs; for an external article URL, ask for the text if fetch is unavailable)
- Primary X goal: replies, reposts, likes, or bookmarks

## Steps

1. **Extract the spine.** Strip the source platform's shell and isolate the one claim, story, or number worth keeping.
2. **Choose the container.** One claim or number -> single tweet. A teach or build -> thread (5 to 9 tweets). A carousel or listicle -> thread, one slide per tweet. A long video -> thread delivering the payoff.
3. **Re-hook for X.** X has no fold, so line 1 carries the punch. Rewrite the first line using the `X1` to `X11` map in `references/hooks.md`, picked by the goal.
4. **Refit the format.** Stay under 280 characters per tweet (emoji = 2). One idea per tweet; cut connective tissue from the source.
5. **Strip off-platform artifacts.** Remove "link in bio", "smash subscribe", "read more below", hashtag walls, platform-only @-handles, and meta openers ("as I wrote on LinkedIn").
6. **Verify.** Run `scripts/validate_social.py --mode x-short` (or `--mode x-thread`; add `--voice-override` when a voice skill is active) on every draft. Keep source facts and numbers exact. Check against `SKILL.md`, `references/x-growth/algorithm-heuristics.md`, and root anti-slop rules (or run `copy-edit` / active voice verifier).

## Native-fit rules

- **LinkedIn post -> X:** cut about 40%. Rewrite the hook; remove warm-up lines.
- **Blog / newsletter -> X:** open with the single most quotable claim, then thread the supporting beats instead of summarizing the whole piece.
- **YouTube script -> X:** lead with the video's payoff over its intro.
- **Carousel / listicle -> thread:** one item per tweet, each with its own opening hook.
- **Instagram / TikTok caption -> X:** strip heavy emoji and hashtag blocks.

## Repurpose rules

- Rebuild the hook and rhythm from the spine; never paste the source verbatim and trim.
- Keep the source's claim, qualifiers, and numbers intact. Never invent missing details; flag `[NEED: ...]`.
- One natural product mention max; avoid hard-selling.
- No external link in tweet 1 (move it to a reply or tweet 2+).
- No ALL CAPS first lines for intensity.

## Output

Return directly:
1. **Mapping summary:** source -> X container (tweet or N-tweet thread), `X` formula ID, primary goal, and character count per tweet.
2. **Clean copy-paste blocks**, ready to post. Never publish or schedule.
