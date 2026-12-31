"""Check a running site: layout at many widths, phone load, pictures, links, share card.

    python site_check.py http://localhost:3000 --pages . about --out check

Needs: pip install playwright, plus Chrome or Edge. Exit 1 = a pass mark failed, 2 = could not run.
"""
import argparse
import base64
import pathlib
import re
import statistics
import sys
from urllib.parse import urldefrag, urljoin, urlparse

from playwright.sync_api import Error, sync_playwright

WIDTHS = [(320, 640), (390, 844), (768, 1024), (1366, 768), (1920, 1080), (2560, 1440)]
LCP_MS, CLS, BLOCKING_MS, IMAGE_KB = 2500, 0.1, 200, 200

# Buffered observers miss nothing that happens before we read them.
OBSERVE = """
window.__m = {lcp: 0, cls: 0, long: []};
new PerformanceObserver(l => l.getEntries().forEach(e => __m.lcp = e.startTime))
  .observe({type: 'largest-contentful-paint', buffered: true});
new PerformanceObserver(l => l.getEntries().forEach(e => { if (!e.hadRecentInput) __m.cls += e.value }))
  .observe({type: 'layout-shift', buffered: true});
new PerformanceObserver(l => l.getEntries().forEach(e => __m.long.push(e.duration)))
  .observe({type: 'longtask', buffered: true});
"""

# Measured with overflow clipping lifted: `overflow-x: hidden` on html/body hides the
# scrollbar but still cuts content off, which is the same bug for the visitor.
OVERFLOW = """() => {
  const w = document.documentElement.clientWidth, out = [];
  const clipped = el => { for (let p = el.parentElement; p && p !== document.body; p = p.parentElement)
    if (getComputedStyle(p).overflowX !== 'visible') return true; return false; };
  for (const el of document.body.querySelectorAll('*')) {
    const r = el.getBoundingClientRect(), s = getComputedStyle(el);
    if (!r.width || !r.height || s.visibility === 'hidden' || s.opacity === '0') continue;
    if (el.closest('[aria-hidden="true"]') || s.position === 'fixed' || clipped(el)) continue;
    if (r.right > w + 1 && r.left < w) out.push(el.tagName.toLowerCase() + (el.id ? '#' + el.id : '')
      + (typeof el.className === 'string' && el.className ? '.' + el.className.trim().split(/\\s+/)[0] : ''));
  }
  return {scrolls: document.documentElement.scrollWidth > w + 1, out: [...new Set(out)].slice(0, 4)};
}"""

FACTS = """() => {
  const q = s => document.querySelector(s), c = s => q(s)?.content || '';
  const name = el => (el.innerText || el.getAttribute('aria-label') || el.title
    || el.querySelector('img[alt]:not([alt=""])')?.alt || el.querySelector('svg title')?.textContent || '').trim();
  return {
    title: document.title.trim(), description: c('meta[name="description"]'), viewport: c('meta[name="viewport"]'),
    ogImage: c('meta[property="og:image"]'), lang: document.documentElement.lang, canonical: q('link[rel="canonical"]')?.href || '',
    h1: document.querySelectorAll('h1').length,
    icons: [...document.querySelectorAll('link[rel~="icon"],link[rel="apple-touch-icon"]')].map(l => l.href),
    noAlt: [...document.images].filter(i => !i.hasAttribute('alt')).map(i => i.currentSrc || i.src),
    noSize: [...document.images].filter(i => !(i.getAttribute('width') && i.getAttribute('height'))
      && getComputedStyle(i).aspectRatio === 'auto').length,
    big: [...document.images].filter(i => i.clientWidth > 0 && i.naturalWidth > 600
      && i.naturalWidth > i.clientWidth * devicePixelRatio * 2).map(i => `${i.currentSrc} is ${i.naturalWidth}px, shown at ${i.clientWidth}px`),
    noName: [...document.querySelectorAll('a[href],button')].filter(e => e.offsetParent && !e.closest('[aria-hidden="true"]') && !name(e))
      .map(e => e.outerHTML.slice(0, 80)),
    links: [...document.querySelectorAll('a[href]')].map(a => a.href),
  };
}"""


def short(url):
    p = urlparse(url)
    return (p.path or "/") if len(url) < 300 else url[:60] + "..."


def launch(p):
    for channel in ("chrome", "msedge", None):
        try:
            return p.chromium.launch(channel=channel) if channel else p.chromium.launch()
        except Error:
            pass
    sys.exit("No browser found. Install Chrome or Edge, or run: python -m playwright install chromium")


def phone_load(browser, url, fail):
    """One first visit with an empty cache. Returns the open context, page and numbers."""
    ctx = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                              is_mobile=True, has_touch=True)
    page = ctx.new_page()
    page.add_init_script(OBSERVE)
    cdp = ctx.new_cdp_session(page)
    cdp.send("Network.enable")
    cdp.send("Network.emulateNetworkConditions", {"offline": False, "latency": 150,  # ordinary 4G, bytes/s
             "downloadThroughput": 8e6 / 8, "uploadThroughput": 750e3 / 8})
    cdp.send("Emulation.setCPUThrottlingRate", {"rate": 4})
    kinds, sizes = {}, {}
    cdp.on("Network.responseReceived", lambda e: kinds.update({e["requestId"]: (e["type"], e["response"]["url"])}))
    cdp.on("Network.loadingFinished", lambda e: sizes.update({e["requestId"]: e["encodedDataLength"]}))
    # Vercel's own scripts exist only once deployed, so locally their 404 means nothing.
    local = urlparse(url).hostname in ("localhost", "127.0.0.1")
    page.on("response", lambda r: r.status >= 400 and not (local and "/_vercel/" in r.url)
            and fail(f"{r.status} {short(r.url)}"))
    page.on("requestfailed", lambda r: "ABORTED" not in (r.failure or "") and fail(f"request failed: {short(r.url)}"))
    page.on("pageerror", lambda e: fail(f"script error: {str(e)[:120]}"))
    page.goto(url, wait_until="load", timeout=45000)
    page.wait_for_timeout(2500)
    m = page.evaluate("__m")
    pictures = [(n, kinds[r][1]) for r, n in sizes.items() if kinds.get(r, ("",))[0] == "Image"]
    return ctx, page, {"lcp": m["lcp"], "cls": m["cls"], "kb": sum(sizes.values()) / 1024,
                       "blocking": sum(max(0, d - 50) for d in m["long"]), "pictures": pictures}


def check_page(browser, url, shots, fail, warn):
    """Phone-profile load first, then every width."""
    runs = []
    for left in (2, 1, 0):  # median of 3: a single timing swings by 2x on a busy computer
        ctx, page, m = phone_load(browser, url, fail)
        runs.append(m)
        if left:
            ctx.close()
    lcp, cls, blocking, kb = (statistics.median(r[k] for r in runs) for k in ("lcp", "cls", "blocking", "kb"))
    print(f"  phone load, middle of 3: main content {lcp / 1000:.2f} s, shift {cls:.3f}, "
          f"blocking {blocking:.0f} ms, {kb:.0f} KB")
    if not lcp:
        fail("main content time could not be measured")
    if lcp > LCP_MS:
        fail(f"main content takes {lcp / 1000:.2f} s (pass: {LCP_MS / 1000} s)")
    if cls > CLS:
        fail(f"layout shifts {cls:.3f} (pass: {CLS})")
    if blocking > BLOCKING_MS:
        fail(f"page is frozen for {blocking:.0f} ms while loading (pass: {BLOCKING_MS} ms)")
    if kb > 500:
        warn(f"first load is {kb:.0f} KB (pass: 500 KB for 2D, 1 MB for 3D)")
    for n, u in m["pictures"]:
        if n > IMAGE_KB * 1024:
            fail(f"picture is {n / 1024:.0f} KB (pass: {IMAGE_KB}): {short(u)}")

    f = page.evaluate(FACTS)
    for key in ("title", "description", "viewport", "lang"):
        if not f[key]:
            fail(f"missing {key}")
    if f["h1"] != 1:
        warn(f"{f['h1']} main headings (h1), expected 1")
    if not f["canonical"]:
        warn("no canonical address")
    for u in f["noAlt"]:
        fail(f"picture without alt text: {short(u)}")
    for t in f["big"]:
        warn(f"picture larger than needed: {t}")
    if f["noSize"]:
        warn(f"{f['noSize']} pictures without width and height")
    for t in f["noName"]:
        fail(f"link or button with no readable name: {t}")

    # Share card and tab icons: size is read by decoding them, not from the file name.
    og = f["ogImage"]
    if not og:
        fail("no share picture (og:image)")
    elif not og.startswith("http"):
        fail(f"share picture needs a full https address: {og}")
    # A share card points at the live site; check the copy being tested instead.
    og_here = urljoin(url, urlparse(og).path) if og else ""
    probe = ctx.new_page()
    probe.goto("about:blank")
    for kind, u in [("share picture", og_here)] * bool(og) + [("tab icon", i) for i in f["icons"]]:
        if u.startswith("data:"):
            continue
        r = ctx.request.get(u, fail_on_status_code=False)
        if r.status >= 400:
            fail(f"{kind} is missing ({r.status}): {short(u)}")
            continue
        if "svg" in r.headers.get("content-type", "") or u.endswith(".svg"):
            continue
        w, h = probe.evaluate("""async b => { const i = new Image(); i.src = 'data:image/*;base64,' + b;
            try { await i.decode() } catch { return [0, 0] } return [i.naturalWidth, i.naturalHeight] }""",
            base64.b64encode(r.body()).decode())
        if kind == "tab icon" and w > 512:
            fail(f"tab icon is {w}x{h} px (512 or less): {short(u)}")
        if kind == "share picture" and (w, h) != (1200, 630):
            warn(f"share picture is {w}x{h}, expected 1200x630")
        if kind == "share picture" and len(r.body()) > 300 * 1024:
            warn(f"share picture is {len(r.body()) / 1024:.0f} KB, chat apps prefer under 300")
    ctx.close()

    ctx = browser.new_context()
    page = ctx.new_page()
    page.goto(url, wait_until="load", timeout=45000)
    slug = re.sub(r"\W+", "-", urlparse(url).path).strip("-") or "home"
    for w, h in WIDTHS:
        page.set_viewport_size({"width": w, "height": h})
        page.wait_for_timeout(350)
        o = page.evaluate(OVERFLOW)
        if o["scrolls"]:
            fail(f"scrolls sideways at {w}px: {', '.join(o['out']) or 'cause not found'}")
        elif o["out"]:
            warn(f"runs past the edge at {w}px (cut off or decoration?): {', '.join(o['out'])}")
        page.screenshot(path=str(shots / f"{slug}-{w}.png"))
    ctx.close()
    return f["links"]


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("base")
    a.add_argument("--pages", nargs="+", default=["."], help="addresses under the site, no leading slash; . is the home page")
    a.add_argument("--out", default="site-check")
    a = a.parse_args()
    if any(re.match(r"[A-Za-z]:[\\/]", x) for x in a.pages):
        sys.exit("Git Bash turned a page like /about into a folder path. Write pages without the slash: --pages . about")
    sys.stdout.reconfigure(encoding="utf-8")
    shots = pathlib.Path(a.out)
    shots.mkdir(parents=True, exist_ok=True)
    fails, links = 0, set()

    with sync_playwright() as p:
        browser = launch(p)
        for path in a.pages:
            url = urljoin(a.base.rstrip("/") + "/", path.lstrip("/") or ".")
            print(f"\n{url}")
            seen = set()

            def say(kind, text):
                nonlocal fails
                if text not in seen:
                    seen.add(text)
                    fails += kind == "FAIL"
                    print(f"  {kind} {text}")
            try:
                links |= set(check_page(browser, url, shots, lambda t: say("FAIL", t), lambda t: say("warn", t)))
            except Error as e:
                say("FAIL", f"could not check this page: {str(e).splitlines()[0]}")
        host = urlparse(a.base).netloc
        inside = sorted({urldefrag(u)[0] for u in links if urlparse(u).netloc == host})
        req = browser.new_context().request
        for u in inside[:200]:
            try:
                status = req.get(u, timeout=15000).status
            except Error:
                status = 0
            if status == 0 or status >= 400:
                fails += 1
                print(f"  FAIL broken link ({status or 'no answer'}): {u}")
        print(f"\nlinks inside the site checked: {min(len(inside), 200)} of {len(inside)}")
        browser.close()
    print(f"screenshots: {shots.resolve()}")
    print("RESULT: " + (f"{fails} failed" if fails else "passed. Now look at the screenshots and test a real phone."))
    sys.exit(bool(fails))


if __name__ == "__main__":
    main()
