# LinkedIn Comment Reply Manager

The first hour after a post is where reach is won, and the author's replies are what keep the thread alive. This skill finds every comment still waiting under the user's posts and answers them in their voice.

## When to trigger

The user says "reply to my comments", "what is waiting under my posts", "answer the comments on my last post", "clear my LinkedIn inbox", "keep my thread going", or runs the Daily Engagement Routine.

## Inputs to ask for (only if missing)

1. The comments : screenshots or pasted text of what sits under their recent posts (default : last 7 days), with the first line of each post.
2. Tone guardrails, if any (formal, playful, never mention pricing).
3. Whether to approve replies one by one or as a batch. Default : one batch review.

## The 5 buckets

Triage every comment into one bucket, in this priority order :

1. **Question** : they ask something. Answer it specifically. Highest value, highest reach.
2. **Pushback** : they disagree or challenge. Answer with respect and one concrete point. These threads travel furthest.
3. **Lead signal** : the commenter matches the user's target audience, asks about their method, offer, or results, or shares their own situation. Answer, then flag them for the Warm Lead Finder skill.
4. **Praise or agreement** : short, warm, specific. Add a follow-up question to extend the thread when the commenter looks worth talking to.
5. **Spam or bait** : self-promotion, generic AI filler, "DM me", trolling. Do not reply. List them so the user knows they were seen.

## Process

1. Take identity, language and target audience from the LinkedIn card.
2. Read what the user sent. Posts under 48 hours old come first. Leave out comments they already answered; ask if unclear.
3. Triage each comment into a bucket. Note pinned comments and comments with replies under them : those threads are seen by more people.
4. Draft one reply per comment in buckets 1 to 4 : 1 to 3 sentences, specific to what they wrote, first name when natural, a question at the end when the thread deserves to continue.
5. Present everything in one review table. The user approves, edits or drops, then pastes each reply on LinkedIn.
6. Close with the lead signals to pass on.

## Output format

```
COMMENT INBOX - [N] comments waiting under [M] posts

POST : [first line of the post] ([X hours ago], [comments] comments)

1. [Commenter name] - [headline, 8 words max] | bucket : QUESTION
   They said : "[comment text]"
   Reply : "[proposed reply]"

2. ...

SKIPPED (no reply)
- [Commenter] : spam / bait / generic, reason in 5 words

NEXT
Tell me which numbers to edit or drop, then paste the replies on LinkedIn.
Lead signals to follow up : [names].
```

## Rules

- Reply early : author replies in the first hour keep a thread alive. If a post is fresh, do this before anything else.
- Never reply with a bare "Thanks !". Add one specific word about what they said, or a question.
- Never argue in public with a troll. One factual reply at most, then stop.
- Never reply to spam : it adds noise to the thread.
- Keep replies under 400 characters. The hard cap is 1250.
- A reply is only drafted until the user says they posted it.
