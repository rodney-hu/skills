# X (Twitter) Posting Heuristics

Synthesized from the open-sourced X recommendation algorithm (`the-algorithm`), public X engineering statements, and observed creator data. Platform weights and limits shift; verify live X specs before publishing. Numbers marked "reported" are community-measured.

## Contents

- Signal weights (relative reach impact)
- The first 30 to 60 minutes
- Reach suppressors
- Reach amplifiers
- Character and format limits
- Threads
- Timing
- Bookmarks
- Pre-publish checklist

## Signal weights (relative reach impact)

X's ranker scores predicted engagement, and engagement types carry unequal weight. Reported relative weights:

| Signal | Relative weight | Note |
|---|---|---|
| **Reply** (esp. with author reply back) | highest positive | a real conversation is the strongest signal |
| **Repost** | high | pushes the post into a new follower graph |
| **Profile click then engage** | high | signals the account is worth following |
| **Bookmark** | high | private save tied to reference-worthy content |
| **Long dwell / "Show more" expand** | medium-high | reading the whole post counts |
| **Video completion (50%+)** | medium-high | for video tweets |
| **Like** | low | light reach; social proof for the next reader |
| **Negative: "Not interested", mute, block, report** | heavy penalty | one report outweighs many likes |

Aim the first tweet at replies, reposts, and bookmarks. Likes add social proof but add little reach.

## The first 30 to 60 minutes

- The opening window sets the trajectory. Early replies and reposts tell the ranker to widen distribution.
- **Reply to early replies fast.** Author replies pull the conversation up the thread.
- 3+ substantive replies in the first 30 minutes earns a second distribution test.

## Reach suppressors

- **External links in the tweet body** suppress reach. Put the link in a reply to your own tweet, or in tweet 2+ of a thread.
- **Engagement bait** ("RT if you agree", "reply YES") is downranked.
- **Repeated near-duplicate posts** (same tweet reworded) trip a similarity penalty.
- **High mute/block/report rate** collapses distribution fast and recovers slowly.
- **Too many hashtags.** Zero or one reads as native; two or more reads as spam.

## Reach amplifiers

- **X Premium / verified** gets a reported reach boost and longer-tweet ability (25,000 chars, longer video). Replies from verified accounts rank higher in threads.
- **Native video** is favored. Upload directly to X instead of linking out to YouTube.
- **Threads read to the end** (deep tap-through) signal quality.
- **Active author replies** compound reach over hours.

## Character and format limits

| Item | Standard | X Premium |
|---|---|---|
| Tweet text | 280 chars | 25,000 chars |
| Images per tweet | 4 | 4 |
| Image size | 5 MB | 5 MB |
| Video length | 2 min (140s) | longer (plan tier dependent) |
| Video size (API) | 512 MB | 512 MB |

- **Emoji count as 2 characters** toward the 280 limit on X. Two emoji push a 278-display-char tweet over budget.
- Leave ~6 characters per post for a `1/` or `(1/N)` thread marker.

## Threads

- **Tweet 1 is the entire funnel.** It promises a payoff and opens a loop.
- **Front-load the value.** Tap-through decays with depth, so put the strongest item at position 1 or 2.
- **Target 5 to 9 tweets** for a teaching or list thread. Longer threads work only when the story holds attention.
- **Make each tweet stand alone** so a reader landing mid-thread from a quote tweet still gets value.
- **Close the last tweet** with the most quotable line and one clear ask (bookmark, follow, or "reply with yours").

Reply vs quote tweet: see `references/x-growth/reply-drafter.md`.

## Timing

| Audience | Best windows (local) |
|---|---|
| US tech / builders / founders | Tue-Thu 9-11 AM ET, second bump 1-3 PM ET |
| Global mixed | weekday mornings in the audience timezone |
| Night-owl builders | 8-11 PM for build-in-public content |

- Weekdays beat weekends for B2B and tech. Weekends work for personal and story threads.
- X moves faster than LinkedIn (active life measured in hours). Posting 2 to 4 times a day is normal for active accounts.

## Bookmarks

Bookmarks are a ranked quality signal and reward reference-worthy content: lists, frameworks, hard numbers, and repeatable how-tos. The Mini-List (X5), Listicle-Thread (X7), How-I Teardown (X10), and Data-Point (X2) formulas in `references/hooks.md` target bookmarks directly.

## Pre-publish checklist

- [ ] First tweet stops the scroll alone (no fold to lean on).
- [ ] Passes `SKILL.md` and root anti-slop rules.
- [ ] Uses at least one concrete, sourced number where the claim allows it.
- [ ] No external link in tweet 1 (move it to a reply or tweet 2+).
- [ ] 0 or 1 hashtag, at the end.
- [ ] 0 to 1 emoji, only if it earns its place (none on serious takes).
- [ ] Single tweet under 280 chars (emoji = 2 each), or a deliberate thread.
- [ ] Thread tweet 1 opens a loop; the body closes it.
- [ ] Close is a landing line or one specific ask (avoid "what do you think?").
- [ ] One clear primary goal (replies, reposts, likes, or bookmarks).
