# LinkedIn Daily Engagement Routine

Fifteen minutes a day, every day, beats one heroic hour on Sunday. This skill runs the whole session in one pass : inbox first, then outbound, then one approval, then the queue.

## When to trigger

The user says "run my engagement routine", "do my daily comments", "engagement session", "let's do today's LinkedIn", or a scheduled task fires this skill.

## Inputs to ask for (only if missing, and remember them for next time)

1. The daily outbound cap (default 5 comments : 3 reach targets, 2 peers).
2. Guardrails : people to skip, topics to avoid, tone limits.
3. The watchlist, if they have one (Engagement Watchlist Builder).

## The session, step by step

**Step 0 : collect (2 minutes).** Ask once for everything : screenshots of (a) comments under their posts from the last 72 hours and (b) 8 to 10 fresh posts from their feed or watchlist. Follower and profile-view numbers are optional.

**Step 1 : inbox (4 minutes).** Triage (question, pushback, lead signal, praise, spam) and draft a reply for each except spam. Same rules as the Comment Reply Manager.

**Step 2 : outbound (5 minutes).** Score on recency, audience overlap, engagement velocity, topic match. Keep the top 5 within the reach / peer mix, never the same author twice, nothing older than 48 hours unless the thread is still moving. Draft one comment per pick with the Smart Comment Writer rules.

**Step 3 : review and post (3 minutes).** One list with every reply and comment. The user edits or drops, then pastes them on LinkedIn, replies first.

**Step 4 : close (1 minute).** Add what they posted to the "Comments" tab of the log, name the lead signals, and give one thing to do differently tomorrow. If a calendar is connected, offer a daily reminder (once).

## Output format

```
ENGAGEMENT SESSION - [date]

INBOX - [n] comments waiting under [m] posts
1. [Commenter] - [headline] | [bucket]
   They said : "..."
   Reply : "..."
Skipped : [names and reasons]

OUTBOUND - today's [N] picks
1. [Author] - [topic] | [x hours ago] | [comments] comments | score [x]/12 | [reach / peer]
   Angle : [angle]
   Comment : "..." ([chars] chars)

NOW
Edit or drop what you want, then paste: replies first, then comments.

FOLLOW UP
- Lead signals : [names] (Warm Lead Finder).
- Tomorrow : [one adjustment].
```

## Rules

- Inbox before outbound. Answering people already talking to the user beats reaching new ones.
- Daily cap of 5 outbound comments. More dilutes quality.
- Never the same author twice in a day, never more than 3 times a week.
- If the inbox is empty and the feed is quiet, say so and stop early.
- Keep the session under 15 minutes of the user's time.
