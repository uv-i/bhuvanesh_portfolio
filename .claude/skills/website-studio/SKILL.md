---
name: website-studio
description: Plan, design, build, update and launch a website for any person, business or idea, from first interview to live site. Use when the user asks for a new website, landing page, portfolio, shop, gallery, studio or class site, or wants an existing site redesigned, extended, sped up, fixed on phones or checked before launch. Also use for a resume or CV kept with a site - writing one, rendering it to PDF, adding a new project or job to a portfolio and its resumes together, or handing a site over so another machine or another agent (Codex and others) can update it. Also for pictures made from a site - wallpapers, share cards, greeting cards, banners, short clips. Interviews first, collects references, decides static / editable / dynamic, shows 2D and 3D sample designs to choose from, then builds and measures. Not for a UI inside a game, or for a one-off page or mock nobody will host.
---

# Website Studio

The visitor's one action comes first, the look serves it, and speed is a pass mark, not a
wish. Works without any MCP or plugin: when one is available (image generator, design tool,
CMS, Blender) use it, otherwise do the step by hand and say so.

## Pick the mode

| Mode | When | Start at |
|---|---|---|
| **New site** | Empty folder, or no site yet | Step 1 |
| **Update** | A site already exists | "Updating a site" below |

Resume, don't restart: if `SITE.md` exists in the project root, read it first and continue
from the step it names.

## SITE.md

One file in the project root holds every decision, so any later session or other agent can
carry on. Create it at the end of step 1 from the template in `references/interview.md` and
update it at every gate. Never put a password, key or customer's details in it.

## The repo must be enough

Assume the next update comes from a different machine, a different account or a different
agent that has none of your memory, this skill or this chat. Before calling any site done,
a fresh clone must hold everything needed to change and republish it:

- **`AGENTS.md`** in the root: what the site is, a table of paths, set-up on a new machine,
  the rules, step-by-step recipes for the two or three most common updates, facts that repeat
  and must change together, how to check, how to ship. Plain commands, no agent-specific
  tools. Add a `CLAUDE.md` holding only `@AGENTS.md` so Claude Code reads the same file.
- **`SITE.md`**: the decisions and the content rules the owner set ("never call this one
  solo", "years count from 2018"). A rule that lives only in your memory is lost.
- **The source of every generated file** (resume PDF, share card, icons) and the script that
  makes it. A PDF with no source in the repo cannot be updated anywhere else.
- **Private values out, by design**: a phone number, address or key goes in an uncommitted
  file with a committed `*.example` beside it. The build works without it.
- **A copy of this skill** at `.claude/skills/website-studio/`, named in AGENTS.md, for work
  bigger than a recipe.

Check for files your git ignores or excludes locally (`git status --ignored`,
`.git/info/exclude`): anything the site depends on that shows up there exists on one disk only.
Test the handover by reading AGENTS.md as a stranger: could you add one item and ship?

## Portfolio with a resume

Read `references/portfolio-resume.md` when the site shows a person's work, or when a resume
or CV is asked for with or without a site. In short: the resume is plain single-column HTML
rendered to PDF by `scripts/resume_pdf.py`, which fails when it passes the page limit; a new
project goes into the site and every resume in the same change; and no role, number or date
is written that the owner or a public page did not give.

## Pictures from the site

Read `references/pictures.md` when asked for a wallpaper, share card, greeting, banner or clip
based on a site. Capture the real scene or reuse its real models, and commit the source.

## New site: seven steps, four gates

A **gate** means stop and wait for the user's pick. Never pass one on your own, even when
told to work without asking: a wrong look costs a full rebuild.

**1. Interview.** Read `references/interview.md`. Ask in small groups and skip what the
user has already told you. Push back on answers that don't add up.
**Gate A:** the user confirms the one-paragraph brief.

**2. References.** Ask for 3-5 sites or images they like, and what they like in each. If
they have none, find 5 that differ from each other and let them react. Never design an
unfamiliar trade from its name alone: three styles were once thrown away that way.
References guide layout and mood; never copy their art, photos or text.

**3. Site type.** Read `references/stack.md`. Recommend static, editable or dynamic, name
what you rejected and why, and give the running cost.
**Gate B:** the user agrees the type, where content lives and where it is hosted.

**4. Designs.** Read `references/design.md`. Build 3 samples of the real first screen with
real words: at least one 2D and one with 3D depth. Show each on phone and desktop.
**Gate C:** the user picks one, or says what to mix. Then lock colours, type, button style
and the star of the page in SITE.md.

**5. Assets.** Give two lists: what the user must upload (their work, their face, logo,
prices) and what you will generate (icons, textures, backgrounds, share card).
Never generate or alter a picture of the product or craft being sold, and never invent
reviews, client names, awards or numbers. Mark gaps as visible placeholders.

**6. Build.** In this order, checking on a phone width at each stage:
words and structure → real photos → the main action working end to end → style → motion → 3D.
If time runs out, the site is still useful at any point. Follow `references/quality.md`.

**7. Check and launch.** Run the checker, then the human checks in `references/quality.md`.
**Gate D:** the user says go before anything is made public, and again before any domain,
paid plan or payment account. They create accounts and type keys and passwords themselves.

## Updating a site

1. Read SITE.md, AGENTS.md and the recent history. If either file is missing, write it from
   what you find before changing anything, and ask the owner for the rules you cannot see. Run it, look at it on phone
   and desktop, and run the checker to record the "before" numbers.
2. Ask only what is missing: what should change, what must not, and what is going wrong for
   visitors. Then list the problems you found, worst first.
3. Small fix: make it. New look: go to step 2 above and keep the gates.
4. Keep every public address working, or redirect it. Keep a way back (a tag or branch).
5. Run the checker again and show before and after. A slower site is not finished.

## Rules that hold everywhere

- One main action per screen, and every screen offers a way on in plain words.
- One star per screen. Everything else is quieter.
- When the same complaint comes back twice, question the medium, not the settings.
- Content lives in data files or the CMS, never buried in components, so the next site of
  this kind is new data plus new pictures.
- Say what was measured and what was not. "Fast" without a number is a guess.
- Privacy: collect the least you can. Children, health and payment details need proper
  legal advice before anything is stored.

## Files

- `references/interview.md` - questions, brief and SITE.md template (step 1)
- `references/stack.md` - site type, CMS, hosting, payments (step 3)
- `references/design.md` - samples, 2D or 3D, look and motion rules (steps 4-6)
- `references/quality.md` - speed budget, device rules, launch checks (steps 6-7)
- `references/portfolio-resume.md` - portfolio cards, resume writing, PDF render, adding a project
- `references/pictures.md` - wallpapers, share cards, greetings and clips made from the site
- `scripts/site_check.py` - automatic check of a running site
- `scripts/resume_pdf.py` - copy to the project's `tools/`; renders `resume/*.html`, checks pages
- `assets/resume-template.html` - starting point for a new resume source
