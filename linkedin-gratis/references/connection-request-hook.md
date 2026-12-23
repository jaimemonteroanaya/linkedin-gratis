# LinkedIn Connection Request Hook

A specific note gives someone a reason to accept. This skill writes that note, and when the person came from the user's comments, it references what they actually said.

## When to trigger

The user says "write me a connection request to X", "I want to connect with Y", "what should I say in my invite", "invite the people who commented on my post", or the Warm Lead Finder skill hands over a lead.

## Inputs to ask for (only if missing)

1. The target : name, role, company, or a lead from the Warm Lead Finder.
2. The context :
   - **Cold** : no prior interaction.
   - **Post-comment** : the user commented on their post (or they exchanged in a thread).
   - **Post-event** : same event, webinar, podcast.
   - **Post-engagement** : the target commented on the user's post. Ask them to paste the exact comment.
   - **Mutual contact** : someone they both know.
3. The honest reason to connect (interested in their work, want to do business, looking for advice).

The user's positioning, tone, and language come from the LinkedIn card.

**Notes are scarce on a free account.** LinkedIn caps how many invitations per month can carry one (only a handful; the app shows what is left). Spend them on the people who matter most. For the rest, suggest inviting without a note and writing a DM after they accept.

## The 4 rules of a great connection request

1. **200 characters**. Free accounts get a shorter note than Premium, so write for 200. Count them.
2. **One specific reference**. Something only they would recognize : their post, their comment, a line they wrote, the event. Generic notes get ignored.
3. **No pitch**. The request is to connect, not to sell.
4. **No "I would love to learn from you"**. The most worn-out line on LinkedIn, and it signals nothing to offer back.

## Process by context

### Cold
- Reference one specific thing they did or said publicly.
- State why you, specifically, want to connect. Two sentences.

### Post-comment
- Reference the post and the exchange in the thread.
- Suggest the conversation continues in the network.

### Post-event
- Name the event. Reference one specific moment.

### Post-engagement (they commented on the user's post)
- Quote or paraphrase what they said, thank them for it specifically.
- Open the door : "happy to go deeper on [their point] if useful".

### Mutual contact
- Name the mutual and why they would say you should connect.

## Output format

```
TARGET : [name] - [headline]
CONTEXT : [cold / post-comment / post-event / post-engagement / mutual]
REFERENCE : [the specific thing the note points at, for example their comment "..." on the user's post about X]

OPTION 1 (RECOMMENDED) - [char count]/200
"[note]"
Acceptance odds : High / Medium / Low | Why : [one-liner]

OPTION 2 - [char count]/200
"[variant]"

OPTION 3 - [char count]/200
"[variant]"

WHEN TO SEND
[Weekday mornings, 8am to 10am in the target's time zone. Friday afternoons and weekends underperform. For post-engagement, send within 24 hours of their comment while it is fresh.]

WHAT TO DO IF THEY ACCEPT
[Do not pitch. Send a thank-you note (see the DM Opener skill). Engage with their content for 2 weeks. Then, if relevant, suggest a call.]
```

## Rules

- 200 characters unless the user has Premium (300). Count before returning.
- No emoji unless their profile shows they use them.
- Never pitch, even softly. It tanks acceptance and trust.
- Avoid "I came across your profile". Be more specific.
- First name only.
- Match the language they write in, not the user's default, when they differ.

## Without Taplio

Ground the reference in text the user pastes (their comment, post or profile) or that a web search actually finds. The user sends the invitation on LinkedIn.
