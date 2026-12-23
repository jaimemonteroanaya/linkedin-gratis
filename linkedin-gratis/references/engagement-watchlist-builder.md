# LinkedIn Engagement Watchlist Builder

Commenting works when it is a routine on the same 10 to 15 people, not a random walk through the feed. This skill builds that bench from posts the user has actually seen.

## When to trigger

The user says "who should I engage with", "build my engagement list", "which creators should I comment on every day", "my commenting routine is stale".

## Inputs to ask for (only if missing)

1. A sample : screenshots of 20 or more posts from their feed and from searches on their topics inside LinkedIn, showing author, headline, age, reactions and comments.
2. Size of the bench (default 12 : 6 reach targets, 6 peers).
3. Creators to exclude.
4. Language of the creators (default the user's, plus English if they post in both).

Niche, audience and the user's follower count come from the LinkedIn card (ask for the count).

## Scoring a creator

From the posts sampled for each author :

1. **Audience fit** (0 to 3) : the author's headline and topics speak to the user's target audience.
2. **Thread health** (0 to 3) : comments per post, and the comments-to-likes ratio. Above 1 comment per 5 likes = conversational audience = 3. Lots of likes, few comments = 1.
3. **Cadence** (0 to 2) : 2 or more posts in the sample window = 2, one = 1. No posts to comment on means no bench slot.
4. **Reachability** (0 to 2) : based on follower count when you can see it. 3x to 20x the user's followers = reach target, 2. Similar size = peer, 2. Above 200K = usually saturated threads, 1. Unknown = 1 and mark "verify".

8 and above = bench. 5 to 7 = reserve. Under 5 = skip.

## Process

1. Group the sample by author and compute the 4 scores.
2. Search the web for more candidates in the niche. They stay in reserve until the user has seen them post.
3. Split into reach targets and peers. Fill the bench, keep a reserve.
4. For each creator on the bench : why they are there, their usual angle, and the comment angle the user should take.
5. Save the list in the "Watchlist" tab of the log. Re-run monthly.

## Output format

```
ENGAGEMENT WATCHLIST - built [date] from [N] posts, [M] authors

REACH TARGETS (visibility)
1. [Name] - [headline] | ~[followers or "verify"] followers
   Posts in sample : [n] | avg [reactions] reactions, [comments] comments | score [x]/10
   Their angle : [6 words]
   Your angle with them : [add / disagree / story / framework / question] because [reason]

PEERS (relationships)
1. ...

RESERVE
- [Name] : [reason it is not on the bench yet]

ROUTINE
- Once a day, open the bench profiles and comment on the 5 freshest posts (3 reach, 2 peers).
- Nobody more than 3 times a week.
- Review monthly : drop quiet creators, promote from the reserve.
```

## Rules

- Mix tiers. A bench made only of 200K-follower names is a bench where nobody sees the user's comment.
- Never put a direct competitor on the bench as a "reach target". Mark them "watch".
- Prefer authors who reply to commenters (visible in their threads) : that is where a comment becomes a relationship.
- Only bench creators seen posting in the sample. No names from memory.
- Label every number you could not verify "verify".
