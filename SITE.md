# SITE.md
Step: 7 of 7 (live, in update mode) | Last gate passed: D | Updated: 2026-12-31

## Brief
**Bhuvaneshwaran M** shows studios and recruiters what he has shipped. They arrive from
LinkedIn, job applications and his resume, on desktop and phone, and we want them to **get in
touch or open the resume**. He updates it himself, with an agent, whenever a game ships.

## Main action, and where it leads
Contact section (email, LinkedIn) and `resume.pdf`.

## Pages, one purpose each
One page: hero, gameplay reel, shipped work by studio (newest first), how I build, teaching,
contact.

## Type, content, hosting, monthly cost
Static. Plain HTML, CSS and JS in this repo, hosted on Vercel, no cost. Rejected: a framework
or CMS, because one technical owner changes it a few times a year.

## Locked look
Dark by default, light "paper" theme on the toggle. Colours, type and the one easing curve are
the variables at the top of `styles.css`; components read those and never a raw colour.
Display: Bricolage Grotesque. Body: IBM Plex Sans. Labels and numbers: JetBrains Mono. Fonts
are stored in `fonts/`. The star of the page is the work timeline.

## Content rules (decided with the owner)
- Every card says what he built, not what the team built.
- "8+ years" counts game development only, from Feb 2018. It becomes "9+" after 2027-02-12;
  the 2012-17 teaching years are never added to it.
- 2010-2017 appears as a short "Earlier career" block so it never reads as a gap. The
  three-month 2016 AR job is left out by his choice.
- The 10+ Unity WebGL games were all made at Visceral Technology, for Hike and Shopsy only.
- Infibee Unity training was 2026 only and is finished: past tense.
- As Lead at Hornbillfx he hired, ran performance reviews and code reviews, wrote design
  documents and brought AI coding tools to the team. Safe to state.
- Island numbers are lifetime figures from fortnite.gg, with the read date in an HTML comment.
  Live counts are not used: they fall as an island ages. A new island with small numbers shows
  none until they are worth showing.
- Guess Who launched before he joined: its totals are the island's, and no peak figure is shown.
- Build A Dorm Room is credited as "UEFN developer", not solo. Break The Egg is solo.
- The public resume and this repo carry no phone number.

## Measured
Not re-measured since launch. Run the checker in `.claude/skills/website-studio/scripts/`
before and after any change to layout, media or scripts.

## Decisions log
- 2026-12-31: resume sources moved into `resume/` so any machine can render them; phone kept in
  an uncommitted `private.json`. The separate phone resume became a private render of the main one.
- 2026-12-31: Unity resume puts "AI-First Development" after work experience.
- 2026-12-31: resume line spacing 1.24 to 1.22 to hold two pages after a new project.
