# AGENTS.md

How to work on this repo. Written for any coding agent (Claude Code, Codex, others) and for a
person on a fresh machine. `SITE.md` holds the decisions and content rules; read it before
changing any wording or number.

## What this is

Bhuvaneshwaran M's portfolio and resumes. Plain HTML, CSS and JS: no framework, no build step,
no dependencies. Live at https://bhuvaneshportfolio-eight.vercel.app/ from the `master` branch
of `uv-i/bhuvanesh_portfolio`.

| Path | What it is |
|---|---|
| `index.html`, `styles.css` | The whole site. Scripts are inline at the end of `index.html`. |
| `media/` | Stills (`.webp`, 960x540) and 5 s hover loops (`.mp4`). `og.jpg` is the share card. |
| `resume.pdf` | The public resume the site links to. **Generated**: never edit by hand. |
| `resume/*.html` | Resume sources. `resume.html` is the main one; `resume-unity-lead.html` is a variant for Lead / Principal Unity roles. |
| `resume/private.json` | Phone number for private PDFs. Not in git. Copy `private.example.json` to make it. |
| `resume/out/` | Rendered PDFs. Not in git. |
| `tools/resume_pdf.py` | Renders the resumes and fails if one runs over two pages. |
| `tools/og-card.html` | Source of `media/og.jpg`. |
| `.claude/skills/website-studio/` | The full skill this site was built with: use it for a redesign or a new site. |

## Set up on a new machine

1. Clone the repo. You need Python 3.8+ and Edge, Chrome or Chromium. Nothing to install.
2. Preview: `python -m http.server 5173`, then open http://localhost:5173. (Claude Code can
   start the `portfolio` entry in `.claude/launch.json` instead.)
3. For resumes with the phone number, copy `resume/private.example.json` to
   `resume/private.json` and put the real number in. Without it you still get the public PDFs.

## Rules

- Ask before pushing: a push to `master` is what publishes the site.
- Never commit a phone number, `resume/private.json` or anything from `resume/out/`.
- Never invent a number, role, client name or date. If the owner has not given it and a public
  page does not show it, leave it out and ask.
- The role label on each project is the owner's call. Do not write "solo" or "independently"
  unless he said so for that project.
- Say what the code decision was with a `why:` comment when it is not obvious.

## Add a project (the most common update)

1. **Get the facts.** Title, release date, player limit and lifetime numbers come from the
   store page. For a Fortnite island: `https://fortnite.gg/island/<code>` and
   `https://www.fortnite.com/@<creator>/<code>`. Both refuse plain HTTP fetches, so open them
   in a real browser. Ask the owner what *he* built; a store page never says.
2. **Thumbnail.** Take the page's `og:image`, then:
   `ffmpeg -i in.jpg -vf "scale=960:540:force_original_aspect_ratio=increase,crop=960:540" -q:v 78 media/<name>.webp`
3. **Site card.** Copy an `<article class="card">` in the right `.era` block of `index.html`.
   The comment above the first era explains the `.media` attributes. Featured cards go in
   `.scatter`, the rest in `.strip`. Then fix the counts listed under "Keep in step".
4. **Resumes.** Add a `<div class="proj">` to each file in `resume/`. One or two bullets, one
   line each where possible. Run `python tools/resume_pdf.py`.
5. **Check.** Open the site and look at the card; read `resume/out/*.pdf`, both pages.
6. **GitHub profile.** The profile README lives in another repo, `uv-i/uv-i`. Add the project
   to its "Shipped work" table there.

## Keep in step

These repeat. Change one, change them all.

| Fact | Where |
|---|---|
| Years ("8+", "Eight years") | `index.html`: two meta descriptions, og:image alt, hero `.facts`, work intro. Both resumes' summaries. `tools/og-card.html`, then re-render `media/og.jpg` and bump `?v=` on og:image. |
| Games shipped ("20+"), downloads ("300K+"), team ("10+") | Same places as years. |
| Island count ("Seven Fortnite islands") | Visceral era notes in `index.html`. |
| "More from this era · N" | The `.strip-head` of each era: N is the number of cards in that strip. |
| LinkedIn, email, portfolio URL | `index.html` (contact + JSON-LD), both resumes, the `uv-i/uv-i` README. |

## When a resume runs over

`tools/resume_pdf.py` exits 1 when a PDF passes two pages. Win the space back in this order and
stop as soon as it fits:

1. Shorten a bullet whose last line is one or two words, so it drops a line.
2. Merge two short bullets of the same project into one line.
3. Reorder projects so a short block fills the gap at the bottom of page 1. Each `.proj` moves
   to the next page whole, so a tall block near the break leaves a hole.
4. Take line spacing down by 0.02 (it is 1.22 now; do not go under 1.18).

Do not shrink the font, cut the margins or delete a project without asking.

## Share card

`media/og.jpg` is `tools/og-card.html` at 1200x630:

    msedge --headless=new --screenshot=og.png --window-size=1200,630 tools/og-card.html
    ffmpeg -i og.png -q:v 3 media/og.jpg

Then bump `?v=` on the `og:image` URL in `index.html`: chat apps cache the old image by URL.

## Ship

1. `git status` must show no file from `resume/out/` and no `private.json`.
2. Commit, then ask the owner before `git push origin master`.
3. Pushing needs write access to `uv-i/bhuvanesh_portfolio`. If `gh` is signed in to a different
   account, plain `git push` with the repo owner's credentials still works; `gh pr merge` will not.
4. After the push, open the live URL and check the change is there. Whether Vercel builds on
   every push has not been confirmed from this repo: if the site does not change, the owner
   redeploys from the Vercel dashboard.
