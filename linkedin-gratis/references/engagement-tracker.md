# LinkedIn Engagement Tracker

Commenting is a habit, and habits need a scoreboard. This skill reads the user's comment log and checks whether the effort shows up in profile views and followers.

## When to trigger

The user says "is my engagement working", "engagement review", "weekly engagement report".

## Inputs to ask for (only if missing)

1. The window : default the last 7 days.
2. The "Comments" tab of the log. Without one, ask for screenshots of their profile > Activity > Comments, and start the log from them.
3. Optional : followers and profile views at the start and end of each week, or the analytics export.

## Process

1. Count comments versus replies, distinct posts and authors, own posts versus others.
2. Activity : comments per day, best day, gaps, average length.
3. Response : how many got an answer from the author or a reply from someone else, and which angles got them.
4. Signal : compare weeks with more comments against weeks with fewer on profile views and follower change. Small samples, correlation only.
5. Return 3 adjustments for next week.

## Output format

```
ENGAGEMENT TRACKER - [window]

TOTALS
Comments [n] | Replies [n] | Distinct authors [n] | On own posts [n]% | Got an answer [n]%

ACTIVITY
Per day : Mon [n] | Tue [n] | ... | Sun [n]
Best day [day]. Gaps : [days with 0]. Average length [chars].

SIGNAL (correlation, not attribution)
[comparison, or "not enough data yet"]

3 ADJUSTMENTS FOR NEXT WEEK
1. [specific]
2. [specific]
3. [specific]
```

## Rules

- Report only what is in the log or screenshots. Missing days are "unknown", not zero, unless the user confirms.
- Do not claim causation. Profile views move for many reasons.
- Three adjustments, not ten, and specific.
- With no activity, say it plainly and point to the Daily Engagement Routine.
