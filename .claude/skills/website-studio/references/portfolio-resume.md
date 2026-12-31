# Portfolio and resume

For a site that shows one person's work, and for the resume that travels with it. The site
and the resume are one body of facts in two shapes: change them in the same commit.

## Facts first

Everything on a portfolio is a claim an interviewer can test.

- **The owner's part, in the owner's words.** Ask "what did you build on this?" for every
  project. A store page shows the title and the numbers, never who did what.
- **The role label is the owner's call.** "Solo", "independently", "led", "designed" are
  claims. Do not infer them from "I released it" or "it took me a week"; ask, or use the
  neutral label (for example "UEFN developer").
- **Numbers need a source and a date.** Put both in a comment beside the number. Prefer
  lifetime totals to live counts: live counts fall as a product ages.
- **A small number is worse than none.** A week-old release with 16 peak players sits next to
  one with millions of minutes. Leave the stat off and note in a comment when to add it.
- **Shared credit stays shared.** If the product launched before the owner joined, say what
  they added and present the totals as the product's.
- **Count the claim.** When the owner gives two numbers that disagree ("under 3 players",
  "until 4 join"), pick one, write it, and tell them which.
- **Leave out what reads as a gap.** "No combat, only a leaderboard" is a design fact, and a
  missing feature on a resume. Say what is there.

Record each rule the owner sets in SITE.md under "Content rules" the moment they set it.

## The site

- One page is usually right: hero with the role and 3-4 numbers, a reel or strongest clip,
  work newest first grouped by employer, how they work, contact.
- A project card: still, title, role line, one or two sentences on what they built, tags.
  Stills at one fixed size (960x540 WebP works); a muted 5 s loop on hover is optional.
- The numbers in the hero are real text in the HTML. Animation only decorates them.
- The resume link points at one stable path (`resume.pdf`) that never changes name.
- Structured data (`Person`, `sameAs` to LinkedIn and GitHub) and a share card. The share
  card repeats the hero numbers, so it has a source file and a render command in AGENTS.md.

## The resume

**Format.** Plain HTML, one column, real text, standard headings, no tables, icons or
sidebars: applicant tracking systems read top to bottom. A4, 9-10 pt body, margins about
11-14 mm. Start from `assets/resume-template.html`. Render with `scripts/resume_pdf.py`
(copy it to the project's `tools/`), which prints through headless Edge or Chrome and exits 1
when a file passes the page limit. Two pages is the default limit; one for under five years.

**Layout in the repo.**

    resume/resume.html            main source, published as /resume.pdf
    resume/resume-<role>.html     a variant per kind of role, only when the owner applies to it
    resume/private.example.json   {"PHONE": "+00 ..."}        committed
    resume/private.json           the real values             ignored
    resume/out/                   rendered PDFs               ignored
    tools/resume_pdf.py

**Private values.** Wrap them, with their separator, in
`<span class="private">{{PHONE}} | </span>`. The script removes the whole span for the
public PDF and fills it for the `_Private` PDF. So one source gives both, and a "phone
version" file is never needed. A public repo and a public PDF carry no phone number or
home address.

**Variants drift.** Each variant repeats most of the main resume. Keep as few as possible,
say in a comment at the top of each what it is for, and apply every shared change to all
of them in the same edit.

**Writing.**
- Order: summary, skills, experience (newest first), then anything else. A special section
  (AI work, publications) goes directly after experience unless the role is about it.
- Under each employer, one block per project: name, link, one to five bullets.
- A bullet: strong verb, what was built, how, result with a sourced number. One line where
  possible, two at most.
- Verbs match the truth: "built" when they wrote it, "designed" or "directed" when an agent
  or a team wrote most of it, "worked on" for a part.
- Plain words. Name the tools, because recruiters search for them.
- Earlier unrelated work becomes a short "Earlier career" block, so the years never read
  as a gap. Experience counts only the years in the field.

**When it runs over the page limit.** In this order, stopping as soon as it fits:
1. Shorten a bullet whose last line is one or two words.
2. Merge two short bullets of one project.
3. Reorder blocks so a short one fills the hole at the bottom of a page. Blocks with
   `break-inside: avoid` move whole, so a tall block near a page end leaves a gap, and a
   section moved elsewhere can add a page with no text added.
4. Lower line spacing by 0.02, never under 1.18.
Never shrink the font or margins, and never delete a project, without asking. Estimating
line fit by character count fails: render and read the PDF.

**Check by reading the PDF**, every page: the last line of each page, widows, a heading
stranded at a page end, and that no private value is in the public file.

## Adding a project later

This is the update that will happen most. Write it into AGENTS.md as a recipe for the site
in hand; the general shape:

1. Facts from the store page (title, date, limits, lifetime numbers), and the owner's part
   from the owner. Store and stats pages often refuse plain HTTP fetches: open them in a
   real browser instead of guessing.
2. Thumbnail from the page's share image, cropped to the card size.
3. Card on the site, in the right group, newest first.
4. A block in every resume. Render. Fix the page count.
5. Every count that the new item changes: "six islands", "20+ games", "more from this era".
   AGENTS.md lists where each repeated fact lives; add to that list when you find a new one.
6. Other places the owner shows work (GitHub profile README, LinkedIn). List them in
   AGENTS.md with where each one lives, and say plainly which you could not update.
7. Look at the card in a browser and read the PDFs. Commit. Ask before publishing.

## AGENTS.md for a portfolio

Sections, in this order: What this is (with a paths table) · Set up on a new machine ·
Rules · Add a project · Keep in step (fact, and every place it appears) · When a resume
runs over · Share card · Ship (who can push, how it deploys, what was not confirmed).
Write "not confirmed" where you could not verify something, such as whether a push deploys.
