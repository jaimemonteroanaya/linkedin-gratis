# LinkedIn gratis

A free skill that turns Claude into a LinkedIn assistant: it writes posts, reviews drafts, plans your content, makes carousels and drafts replies. It needs no paid tool and no access to your LinkedIn account.

![A carousel made with the skill](images/carousel.png)

**[Download the skill (ZIP)](https://github.com/jaimemonteroanaya/linkedin-gratis/raw/main/linkedin-gratis.zip)**

## Where it comes from

This is an adaptation of [Taplio's LinkedIn skills](https://github.com/TaplioOfficial/taplio-linkedin-claude-skills), and most of the text in the guides is theirs. The original skills are free, but they only run when they are connected to a Taplio account. This version works without one.

| | Original | This version |
|---|---|---|
| Needs a Taplio account | Yes | No |
| Your posts and analytics | Read from your account | You paste them or send a screenshot |
| Publishing and scheduling | From Claude | By hand: Claude gives you the text ready to copy |
| Install | 26 separate skills | One skill with 26 guides |
| Carousels | Script for the slides | Script and a finished PDF |

If you want everything to run by itself on your real LinkedIn data, the original is the better choice.

## Install

**In Claude (web or desktop)**

1. Download [`linkedin-gratis.zip`](https://github.com/jaimemonteroanaya/linkedin-gratis/raw/main/linkedin-gratis.zip). Do not unzip it.
2. Go to **Customize > Skills**, press **+**, then **Create skill** and **Upload a skill**. In some accounts this is under **Plugins > Add > Upload plugin**.
3. Choose the ZIP. Skills need code execution to be on. The [Claude help page](https://support.claude.com/en/articles/12512180-use-skills-in-claude) has the current steps.

**In Claude Code**

```bash
git clone https://github.com/jaimemonteroanaya/linkedin-gratis.git
mkdir -p ~/.claude/skills
cp -r linkedin-gratis/linkedin-gratis ~/.claude/skills/
```

## Try it

Ask in your own language. The guides are in English, but Claude answers in yours.

- "Give me 10 opening lines for a post about my first data project"
- "Review this draft before I publish it" (and paste it)
- "Audit my LinkedIn profile" (and paste it or send screenshots)
- "Plan my posts for the next four weeks"
- "Turn this article into a carousel"

## What is inside

| Area | Guides |
|---|---|
| Writing (9) | Posts, opening lines, closing lines, draft review, stories, repurposing, carousels, analysis of posts that worked, library of examples |
| Strategy (8) | Niche, audience, themes, 4-week calendar, trends, creators to follow, profile, analytics |
| Contacts (9) | Daily routine, posts to comment on, comments, replies, people to follow closely, weekly review, possible contacts, invitations, first messages |

The skill is told never to invent people, posts or numbers, and to say what it could not check. It is also told not to automate LinkedIn, because LinkedIn forbids it and can restrict your account.

## Make a carousel without Claude

The PDF script also works on its own. It needs Python and `reportlab`:

```bash
pip install reportlab
python linkedin-gratis/scripts/carousel_pdf.py examples/carousel.json carousel.pdf
```

The picture above is that example.

## Limits

- It does not see LinkedIn. It works with what you paste, plus public web pages.
- Its scores are opinions, not predictions of how a post will do.
- You still publish, comment and send messages yourself.

## License

[MIT](LICENSE), the same as the original. Copyright of the original skills: Taplio. This project is not made, reviewed or endorsed by Taplio or LinkedIn.

Adapted by [Jaime Montero Anaya](https://github.com/jaimemonteroanaya), with the help of Claude, an AI assistant.
