# LinkedIn Carousel Builder

Carousels reach far because they keep people swiping. This skill writes the script.

## When to trigger

The user says "make a carousel about X", "turn this into slides", "I have a framework, build a carousel", "this would work better as slides".

## Inputs to ask for

1. The topic or framework.
2. The number of slides (default to 8 to 10, the sweet spot).
3. The audience.
4. The CTA goal (DM, profile visit, link click, comment).

## Carousel structure

Always 3 zones :

- **Cover slide (slide 1)** : the hook. One promise, one bold visual idea, no fluff.
- **Value slides (slides 2 to N-1)** : one idea per slide. Title + 1 to 3 short lines + optional micro-example.
- **Closing slide (last slide)** : the CTA. Tell the reader exactly what to do.

## Process

1. Distill the topic into a promise that fits on a cover slide ("7 mistakes that kill your reach", "How I write a LinkedIn post in 12 minutes").
2. Break the promise into N-2 atomic ideas.
3. Order the slides so each one earns the swipe : start with the most counter-intuitive, end with the most actionable.
4. Write a closing slide with one clear CTA ("Save this", "Comment X", "DM me Y", "Follow for more on Z").

## Output format

```
SLIDE 1 - COVER
Title : [the promise]
Subtitle : [optional, one line]
Visual idea : [what to draw / show]

SLIDE 2 - [idea name]
Title : [short, punchy]
Body :
- [line 1]
- [line 2]
- [line 3]
Visual idea : [optional]

... (repeat for each slide)

SLIDE N - CTA
Title : [CTA headline]
Body : [why they should act]
Visual idea : [arrow, button, profile photo, etc.]

CAPTION (the LinkedIn post body that goes with the carousel) :
[2 to 4 short lines that hook, set context, and tell people to swipe]
```

## Rules

- One idea per slide. If a slide has 2 ideas, split it.
- Cover slide title : max 7 words, ideally a number + payoff.
- Closing slide CTA : one action, not three.
- Caption : do not repeat the slides, tease them.
- Slides 2-3 carry the heaviest swipe-through drop. Put your strongest content there.

## Without Taplio

A LinkedIn carousel is a PDF document. After the user approves the slide copy, build the file with `scripts/carousel_pdf.py` from this skill's folder (vertical 4:5 slides):

```
python3 scripts/carousel_pdf.py slides.json carousel.pdf
```

```json
{"footer": "Name", "accent": "#0A66C2",
 "slides": [{"title": "Cover promise", "body": ["Subtitle"]},
            {"title": "One idea", "body": ["Line 1", "Line 2"]},
            {"title": "CTA", "body": ["Why act"]}]}
```

The script draws text only (no emoji, no images). Look at the rendered pages before sending the PDF. If a design tool such as Canva is connected and the user wants visuals, use it instead. The user uploads the PDF to a LinkedIn post as a document and pastes the caption.
