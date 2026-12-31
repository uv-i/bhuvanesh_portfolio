# Quality: speed, devices, launch

## Pass marks
Measured on a production build, phone profile (4G at 8 Mbps and 150 ms, processor slowed 4x).

| Measure | Pass |
|---|---|
| Main content visible (LCP) | 2.5 s or less |
| Layout shift (CLS) | 0.1 or less |
| Reply to a tap (INP) | 200 ms or less. Only real visits show it; before launch keep total blocking under 200 ms |
| First load, 2D page | 500 KB or less |
| First load, 3D page | 1 MB before the page is readable; the rest streams in after |
| Any single picture | 200 KB or less, never more than about 2x its shown size |
| Frame rate, moving pages | 60 on a laptop, 30 or better on a cheap phone |
| Sideways scroll | None from 320 to 2560 px |

If a design can't meet these, change the design and tell the user; don't move the mark.

## How to meet them
- Text and the main picture are in the HTML. Nothing waits for JavaScript to be readable.
- Pictures: AVIF or WebP, several sizes with `srcset`, `width` and `height` always set, lazy
  below the fold, never lazy for the main one.
- Fonts: stored in the project, two families at most, only the letters needed.
- **Check pixel size of everything, the tab icon too.** A 7480 px icon once froze every
  first visit for a second while the 3D code got the blame.
- Trace the browser before optimising your own code. Find the cause, then fix.
- Third-party scripts (chat, maps, embeds) load on click.
- No backdrop blur over a moving canvas on phones.

### 3D
- Load it after the page is readable; the poster picture shows first.
- Merge by material, share geometry corners, draw only what is in view.
- Cap pixels, not just quality: set a pixel budget, and let resolution fall AND recover.
- Split start-up into stages and drive the loader from them, or it looks stuck.
- Prefer modelled detail to extra shader code: shaders slow the first load.
- No WebGL, saved battery or reduced motion gets the still picture and every link.

### Phones
- `html { text-size-adjust: 100% }`, or Android enlarges text out of its box.
- A dark-designed page declares its `color-scheme`, or forced dark mode inverts it.
- Use `svh`/`dvh`, not `100vh`. Respect the notch with safe-area insets.
- Touch targets 44 px or more. Nothing depends on hover.
- Audio unlocks on `click` or `touchend`, not `pointerdown`; test with the silent switch on.

## Automatic check
Serve the production build, then:

    python scripts/site_check.py http://localhost:3000 --pages . gallery contact --out check

Needs `pip install playwright` and Chrome or Edge. It checks widths from 320 to 2560,
load on a slowed phone profile, pictures, broken requests and links, share cards and basic
accessibility, and saves screenshots. Exit code 1 means a pass mark failed.
**Look at the screenshots.** The script can't see ugly, overlapping or off-brand.

## Human checks
- [ ] A real phone, on mobile data, outdoors. A cheap Android if the audience has them.
- [ ] Someone who was told nothing completes the main action while you stay silent.
- [ ] Zoom to 200%, keyboard only, and phone turned sideways.
- [ ] A real order, message or booking goes through and the owner receives it.
- [ ] The owner edits one thing alone (editable sites).
- [ ] Owner has read every word, price, name and credit. Permission exists for every picture.

## Search and sharing
- Every page: its own title, description, canonical address and share picture.
- Share picture 1200x630 with everything important inside the **middle 630x630**: WhatsApp
  crops to a square. Keep it under about 300 KB, give it a full https address, and change its
  `?v=` number when it changes, because chat apps remember the old one.
- In Next.js a page's own `openGraph` REPLACES the site-wide one: repeat the picture.
- Private pages use `noindex`. Never block them in robots.txt, or link previews break too.
- The site address in the settings must be the live one; previews are built from it.
- Local business: matching name, area and hours, plus LocalBusiness structured data.

## Launch
1. Save a way back: tag the current version.
2. Deploy to a preview address. Repeat the checks there, not only on your machine.
3. Gate D: the owner says go.
4. Go live, open it on a phone, send the link to yourself on WhatsApp.
5. Hand over in one page: how to edit, what it costs, who owns each account, what to do if
   it breaks. **Domain, hosting and CMS belong to the owner's own accounts**, not the
   builder's and not an employer's.
6. After two weeks: look at real visits, find where people leave, fix that first.
