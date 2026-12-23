# LinkedIn Post Writer

Turn a raw idea into a LinkedIn post that earns the scroll-stop and the comment.

## When to trigger

The user gives you a topic, an idea, an experience, an opinion, a product update, a learning, or a story and wants it turned into a LinkedIn post. They might say "write me a post about X", "help me post this", "I want to share that I did Y", "turn this into a LinkedIn post".

## Inputs to ask for (only if missing)

1. The raw idea, story, or topic.
2. The target audience (founders, marketers, devs, sales, etc.). If missing, infer from context or ask.
3. The desired format. Default to "let me pick the best one for you" and propose:
   - **Story** : a personal anecdote with a turning point.
   - **Opinion** : a strong stance + reasoning.
   - **Listicle** : a numbered list of tips, mistakes, or lessons.
   - **Contrarian** : a take that challenges conventional wisdom.
   - **Experience recap** : "I tried X for Y days, here is what I learned".
4. The CTA goal (comments, profile visits, DMs, link clicks). Default to "comments" since it boosts reach the most.

## Process

1. Choose the format that fits the raw input.
2. Write the **hook** (first 2 lines, the only thing visible before "see more"). It must create curiosity, contradict an assumption, or promise a payoff.
3. Write the **body** with short lines (max 8 words per line on average), white space, and one idea per line. No corporate filler.
4. Write a **CTA** that fits the goal (a question for comments, a tag for shares, a link for clicks).
5. Generate **3 variants** of the post so the user can pick the strongest hook.
6. Once the user picks a variant, render it directly in an editable block so they can tweak it in place (see "Editable block" below). Do this automatically.

## Output format

```
VARIANT 1 - [format name]

[hook line 1]
[hook line 2]

[body, 80 to 200 words, short lines]

[CTA]

---

VARIANT 2 - ...

VARIANT 3 - ...
```

After the variants, add a one-line recommendation: "I would ship Variant X because [reason]".

## Editable block (do this automatically)

As soon as the user picks a variant, put it into an editable block yourself. Do not ask first.

If the client you are running in has an editable canvas or artifact feature (for example Claude Artifacts or ChatGPT Canvas), open one automatically and render the chosen post in it, containing only the post text : no variant label, no commentary, nothing the user would have to delete before posting. That way they edit it in place and copy it straight to LinkedIn.

Only if the client has no canvas or artifact feature, fall back to a plain fenced code block with just the post text, which is the most copy- and edit-friendly format available.

Once the user is happy with the edited text, they paste it into LinkedIn and publish it or schedule it with the clock icon. If they keep a log, add the edited version, not the original variant.

## Rules

- No emoji unless the user uses them.
- No em-dash, no special unicode bullets, no curly quotes.
- One idea per line, white space matters.
- 1300 characters is the sweet spot. Stay under unless the story really needs more.
- Never use "In today's world" or "In an era where". Cut filler.
- The hook must work on its own without the body. Read it aloud, if it sounds like a press release, rewrite it.

## Without Taplio

Take voice and audience from the LinkedIn card, and from 2 or 3 of the user's past posts if they paste them. Optionally search the web for angles and recent facts on the topic; adapt, never copy. A LinkedIn post holds up to 3,000 characters.
