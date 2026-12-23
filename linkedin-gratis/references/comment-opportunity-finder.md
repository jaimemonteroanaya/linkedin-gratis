# LinkedIn Comment Opportunity Finder

The fastest way to grow on LinkedIn with a small audience : comment on the right posts, early, before the thread saturates. This skill picks them with a method instead of a doom-scroll.

## When to trigger

The user says "where should I comment today", "find me posts to engage with", "I want to grow through comments", "who is posting in my niche right now", "build my visibility through engagement".

## Inputs to ask for (only if missing)

1. Candidates : 8 to 15 posts the user pastes or screenshots from their feed or from the people on their watchlist, each showing author, headline, age, reactions and comments.
2. How many opportunities they want (default 5).
3. Mix between reach targets (bigger audience than theirs) and peers. Default 3 reach, 2 peers.
4. Anyone to skip.

Niche, language, topics and target audience come from the LinkedIn card.

## The 4 filters for a good comment opportunity

Score every candidate 0 to 3 on each filter. A post is worth commenting on at 8/12 or more.

1. **Recency** : hours since publication (the "3h" / "2d" stamp). Under 4 hours = 3, under 12 = 2, under 48 = 1, older = 0 unless the thread is still moving.
2. **Audience overlap** : does the author's headline and topic speak to the user's target audience ? Same audience = 3, adjacent = 2, loosely related = 1, unrelated = 0.
3. **Engagement velocity** : comments per hour since posting (comment count divided by hours old). High and rising = 3. A post with many likes but almost no comments is a 1 : the audience is passive there.
4. **Topic match** : is this a subject where the user has a credible angle to add (their topics and keywords from the LinkedIn card) ? Yes with a specific take = 3, yes in general = 2, tangential = 1, no = 0.

## Process

1. Drop the user's own posts, people on the skip list, and posts older than 48 hours unless the discussion is still moving.
2. Score the rest on the 4 filters. Keep the top N, respecting the reach / peer mix.
3. For each pick, assign the comment angle :
   - **Add** : bring the missing angle, data, or context.
   - **Disagree** : push back on one specific point, with respect.
   - **Story** : a 2-line micro-experience that mirrors or counters the post.
   - **Framework** : a usable mental model or checklist.
   - **Question** : the question that pushes the conversation forward.
4. If the user also sends the top comments of a pick, note which angles are taken and whether the author replies.
5. Return the list and offer to draft the comments (Smart Comment Writer).

## Output format

```
TOP [N] COMMENT OPPORTUNITIES TODAY

1. [Author name] ([followers if known]) - [post topic in 6 words]
   Link : [url if shared]
   Posted : [X hours ago] | [likes] likes, [comments] comments ([velocity] comments/hour)
   Score : [total]/12 (recency [x], overlap [x], velocity [x], topic [x])
   Type : reach target / peer
   Why comment : [one-liner]
   Angle : [add / disagree / story / framework / question]
   Thread check : [angles already taken, author replies yes/no, or "not checked"]

2. ...

SKIPPED
- [Author] : [reason, for example own post, older than 48h, competitor, passive audience]

NEXT
Reply "draft 1" (or "draft all") and I will write the comments for you to paste.

DAILY HABIT
- 5 posts per day, ideally within the first hour after they drop.
- Mix : 3 comments on bigger audiences (visibility), 2 on peers (relationships).
- Best windows : 8am to 10am and 5pm to 7pm in the audience's time zone.
```

## Rules

- Never comment to be seen. Comment to add value. Visibility is the side effect.
- A thread with 100+ comments where the author has stopped replying is saturated. Prefer 10 to 40 comments and a present author.
- Do not recommend the same author twice in one session, and never the user's own post here (own posts are the Comment Reply Manager's job).
- Be honest when a candidate is weak. Five strong picks beat ten filler ones ; if only three clear 8/12, return three.
- Generic agreement comments ("Great post", "100% agree") are never an angle.
