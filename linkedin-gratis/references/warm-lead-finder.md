# LinkedIn Warm Lead Finder

Content brings people to the comments. Most creators never look at who they are. This skill reads the threads under the user's posts and tells them which commenters are worth a conversation, with the reply that opens it.

## When to trigger

The user says "who in my comments is worth talking to", "find leads in my posts", "who should I connect with from my last post", "turn my engagement into conversations", or the Comment Reply Manager flagged lead signals.

## Inputs to ask for (only if missing)

1. Screenshots or pasted comments from their posts in the window (default last 30 days), with each commenter's name and headline.
2. What a lead is for them : the offer, the ideal title, the company stage. For someone not selling anything, a "lead" is whoever could open a door (job, internship, collaboration).
3. How many leads they want (default 10).

## Scoring

Score each commenter on 4 signals, 10 points max.

1. **Fit** (0 to 3) : headline versus the user's target audience and industry. Exact ICP = 3, adjacent = 2, loosely related = 1, off = 0.
2. **Intent** (0 to 3) : asked how the user does it or about the offer = 3, described their own situation or problem = 2, specific praise = 1, generic = 0.
3. **Recurrence** (0 to 2) : commented on 2 or more of the user's posts in the window = 2, once with a long comment = 1.
4. **Reach** (0 to 2) : the headline signals a decision maker (founder, VP, head of) or a creator with an audience = 2, mid-level = 1, unknown = 0.

7 and above = hot. 4 to 6 = warm. Under 4 = not a lead, just a nice human.

## Process

1. Take target audience, offer and language from the LinkedIn card.
2. Score every commenter. Merge duplicates across posts (same name and headline).
3. For each hot or warm lead, write the reply to their comment (specific, no pitch, one question) and pick the next step :
   - **Reply only** : warm, not yet a conversation.
   - **Reply + connection request** : hot, not connected (Connection Request Hook).
   - **Reply + DM** : hot and already connected, or they asked for something (DM Opener).
4. Present the ranked list; the user pastes the replies. Offer to keep the list in the "Leads" tab of the log.

## Output format

```
WARM LEADS - [window], [N] posts read, [M] commenters scored

HOT
1. [Name] - [headline] ([profile link if shared])
   Under : "[post first line]" ([date])
   They said : "[comment]"
   Score : [x]/10 (fit [x], intent [x], recurrence [x], reach [x])
   Reply : "[proposed reply]"
   Next : reply + connection request (reference : their comment about [topic])

WARM
...

NOT LEADS (reply anyway if the Reply Manager has not)
- [Name] : [reason in 5 words]

WHERE THE LEADS COME FROM
- [post] : [n] leads. [post] : [n]. The posts that pull leads are about [pattern] : write more of those.

NEXT
Say "save leads" to add them to your log, or "invite 1" to write the connection note for lead 1.
```

## Rules

- The reply's job is to earn the connection, not to sell. No links, no pitch, no "let's hop on a call".
- One question per reply. Make it easy to answer.
- A commenter is a person, not a row. Use only what they wrote publicly and their public headline.
- Competitors and peers who sell the same thing are not leads. Mark them "peer" ; they can still be worth a relationship.
- Be honest about the sample : only the comments the user sent were scored.
- The user posts every reply themselves.
