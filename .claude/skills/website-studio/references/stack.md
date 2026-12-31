# Site type, content, hosting, payments

Pick the lowest row that does the job. Moving up later is cheap if content is kept as data.

| Type | Choose when | Content lives in | Typical build |
|---|---|---|---|
| **Static** | Owner is technical, or content changes a few times a year | Files in the repo | Plain HTML/CSS, or Astro when pages repeat |
| **Editable** | A non-technical owner changes photos, prices, posts | A CMS such as Sanity; pages rebuild on publish | Astro or Next.js, pre-rendered |
| **Dynamic** | Logins, orders, bookings, progress, anything different per visitor | A database such as Supabase | Next.js, with server code |

A gallery or price list someone edits is **editable**, not dynamic. "Dynamic" means the site
must remember something about a visitor. Mixed sites are normal: pre-render every public
page and make only the account area dynamic.

Keep an existing project's framework unless it is the cause of the problem.

## Words people mix up
- **CDN**: copies of your files near the visitor. The host already includes one.
- **CMS**: where a person edits content. **Database**: where the site stores data.
- Supabase is a database with login and file storage. It is not a CDN or a CMS.

## Editable: rules
- Name fields in the owner's words ("Price", "Photo of the back"), and hide the rest.
- Resize and compress uploads automatically. Owners upload 8 MB phone photos.
- Every field needs a sensible result when left empty.
- The site must still load if the CMS is down: build the content into the pages.
- Watch the owner add one item alone, on their own phone, before launch.

## Dynamic: rules
- Turn on row-level security for every table before the first real record. Test it by
  reading another user's data and being refused.
- Secret keys stay on the server. Only keys designed to be public reach the browser.
- Validate on the server. Rate-limit every form and every AI call.
- Plan backups and how a user deletes their data, on day one.

## Limits to re-check before recommending (last checked 2026-12-30)
Plans change. Open the pricing page before promising a cost.
- **Vercel Hobby** is for non-commercial personal use; commercial sites need a paid plan.
  https://vercel.com/docs/limits/fair-use-guidelines
- **Cloudflare Pages** has a free plan with 500 builds a month. Commercial use is widely
  reported as allowed, not confirmed in their terms: check.
  https://developers.cloudflare.com/pages/platform/limits/
- **Supabase Free** pauses a project after about a week with little database activity, so a
  quiet site breaks. Use a paid plan for a real business.
  https://supabase.com/docs/guides/platform/free-project-pausing
- **Sanity Free** datasets are public: fine for photos and prices, never for customer
  details, orders or enquiries. https://www.sanity.io/pricing

## Payments: leave the door open, build the smallest step
| Stage | Use | Move on when |
|---|---|---|
| 1 | A WhatsApp or enquiry button with the item's name already filled in | Orders arrive weekly and chasing payment hurts |
| 2 | Payment links made in the provider's dashboard | Links are being sent every day |
| 3 | Checkout on the site with a gateway (Razorpay in India, Stripe elsewhere) | - |

To leave the slot open now:
- Give every product an id, name, price as a number, currency and availability.
- Send all buy buttons through one function or component. Today it opens WhatsApp; later
  the gateway replaces its inside and no page changes.
- Reserve the addresses `/order/...` and `/thank-you`, and plan pages for terms, refunds,
  delivery, privacy and contact, which gateways usually ask for.

At stage 3: use the provider's hosted checkout so card details never touch the site, take the
price from the server and never from the browser, and mark an order paid only from the
provider's signed server message. Build in test mode. The owner opens the account, passes
its checks and enters the live keys.

## Forms and contact
- Show what happens next ("I reply within a day on WhatsApp"), and keep the typed text if
  sending fails.
- Send a real message through before launch and have the owner confirm it arrived.
- Phone numbers and emails on a public page get harvested: ask before publishing personal ones.
