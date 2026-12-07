#!/usr/bin/env python3
"""Builds the Wild & Resourceful site.

Posts live in _src/posts/<slug>.html: a JSON header in an HTML comment, then the post body.
Run:  python3 _src/build.py   (writes the pages into the repo root)
"""
import json, re, html, datetime, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "_src"
SITE_URL = "https://wildandresourceful.com"
SITE_NAME = "Wild & Resourceful"
TAGLINE = "Live smarter. Spend less. Explore more."
CATS = ["Outdoors", "Tech", "Trades", "Shopping", "AI", "Deals", "Travel"]

LINKS = [
    ("gumroad", "Gumroad", "https://wildandresourceful.gumroad.com", "All my products live here. This site just links out."),
    ("amazon", "Amazon", "https://link.amazon/B0ajHIUrO", "simplybre's Amazon Page: things I actually use."),
    ("pinterest", "Pinterest", "https://www.pinterest.com/SimplyBreBusiness/", "@SimplyBreBusiness: every post gets a pin."),
    ("instagram", "Instagram", "https://www.instagram.com/glowupinsilence91/", "@glowupinsilence91: products and books."),
]
ICONS = {
    "gumroad": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M5 8h14l-1 12H6L5 8z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/></svg>',
    "amazon": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="9" cy="20" r="1.4"/><circle cx="17" cy="20" r="1.4"/><path d="M3 4h2l2.4 11h10.4L20 7H6.2"/></svg>',
    "pinterest": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 22v-7"/><path d="M8 3h8l-1 6 3 3H6l3-3-1-6z"/></svg>',
    "instagram": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>',
}
DEAL = ("The Subscription Audit Checklist is free on Gumroad right now. Find the subscriptions you're not using before the next renewal hits.",
        "https://wildandresourceful.gumroad.com/l/dmttiu", "Get it on Gumroad →")
# Trending: slugs in order (top = #1). Unknown slugs are skipped.
TRENDING = ["how-to-get-contractor-license-minnesota", "start-house-cleaning-business-school-hours"]

e = lambda s: html.escape(str(s), quote=True)
cslug = lambda c: c.lower()
cat_img = lambda c: f"/assets/img/cat-{cslug(c)}.png"
img_of = lambda p: p.get("photo") or p.get("cover") or cat_img(p["cat"])


def load_posts():
    posts = []
    for f in sorted((SRC / "posts").glob("*.html")):
        raw = f.read_text(encoding="utf-8")
        m = re.match(r"\s*<!--(.*?)-->\s*(.*)", raw, re.S)
        meta = json.loads(m.group(1)); meta["body"] = m.group(2).strip()
        meta.setdefault("slug", f.stem)
        posts.append(meta)
    return sorted(posts, key=lambda p: p["date"], reverse=True)


def fdate(d):
    value = datetime.date.fromisoformat(d)
    return f"{value:%b} {value.day}, {value.year}"


def icons():
    return "".join(f'<a href="{u}" target="_blank" rel="noopener" title="{n}" aria-label="{n}">{ICONS[k]}</a>' for k, n, u, _ in LINKS)


def page(title, desc, path, main, side, active=None, extra_head="", image="/assets/img/cat-outdoors.png"):
    canon = SITE_URL + path
    nav = f'<a href="/" class="{"on" if active is None else ""}">Home</a>' + "".join(
        f'<a href="/category/{cslug(c)}/" class="{"on" if active == c else ""}">{c}</a>' for c in CATS)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE_URL}{image}">
<meta name="twitter:card" content="summary_large_image">
{extra_head}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,500;6..72,700&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css">
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
  <a class="brand" href="/"><b>{SITE_NAME}</b><span>{TAGLINE}</span></a>
  <form class="search" action="/search/" method="get" role="search"><input name="q" type="search" placeholder="Search posts…" aria-label="Search posts"><button type="submit">Search</button></form>
  <div class="icons">{icons()}</div>
  <a class="sub-btn" href="#subscribe">Subscribe</a>
</div></header>
<nav class="cats" aria-label="Categories"><div class="wrap">{nav}</div></nav>
<div class="wrap page"><main id="main">{main}</main><aside id="side">{side}</aside></div>
<footer><div class="wrap"><span>{SITE_NAME}: a blog, not a store. Products live on Gumroad. New posts Monday, Wednesday and Friday.</span><div class="icons">{icons()}</div></div></footer>
<script src="/assets/site.js" defer></script>
</body>
</html>
"""


def sidebar(posts, current=None):
    others = [p for p in posts if p is not current]
    if current:
        others = [p for p in others if p["cat"] == current["cat"]] + [p for p in others if p["cat"] != current["cat"]]
    related = others[:5]
    by = {p["slug"]: p for p in posts}
    trend = [by[s] for s in TRENDING if s in by][:5]
    out = """<section class="subbox" id="subscribe"><h3>Like posts like this?</h3>
<div>Subscribe free. One email when something's actually worth your time:</div>
<ul><li>New blog posts (Mon, Wed, Fri)</li><li>Deals worth clicking, when I find them</li><li>New products, the day they go live</li></ul>
<form class="subForm"><input type="email" name="email" required placeholder="Your email address" aria-label="Your email address"><button class="sub-btn" type="submit">Subscribe — it's free</button></form>
<div class="ok">Thanks! Check your inbox to confirm.</div></section>
<p class="rhythm">New posts every Monday, Wednesday and Friday.</p>"""
    out += '<section class="follow"><h3>Follow &amp; shop</h3>' + "".join(
        f'<a href="{u}" target="_blank" rel="noopener"><span>{ICONS[k]}</span><div><b>{n}</b><small>{e(note)}</small></div></a>' for k, n, u, note in LINKS) + "</section>"
    if related:
        out += '<section><h3>You might be interested in</h3>' + "".join(
            f'<a class="mini" href="/{p["slug"]}/"><span class="thumb"><img src="{e(img_of(p))}" alt="" loading="lazy"></span><div><em>{e(p["cat"])}</em><b>{e(p["title"])}</b></div></a>' for p in related) + "</section>"
    if trend:
        out += '<section><h3>Trending this week</h3><ol class="trend">' + "".join(
            f'<li><div><a href="/{p["slug"]}/">{e(p["title"])}</a><small>{e(p["cat"])} · {fdate(p["date"])}</small></div></li>' for p in trend) + "</ol></section>"
    out += f'<section class="deal"><h3>Deal of the week</h3><p>{e(DEAL[0])}</p><a class="go" href="{DEAL[1]}" target="_blank" rel="noopener">{e(DEAL[2])}</a></section>'
    out += '<section class="browse"><h3>Browse by category</h3>'
    for c in CATS:
        n = sum(1 for p in posts if p["cat"] == c)
        out += f'<a href="/category/{cslug(c)}/"><span>{c}</span><small>{(str(n) + (" post" if n == 1 else " posts")) if n else "Coming soon"}</small></a>'
    return out + "</section>"


def feed_main(posts, cat=None):
    lst = [p for p in posts if not cat or p["cat"] == cat]
    lead = ""
    if cat:
        lead = f'<figure class="banner"><img src="{cat_img(cat)}" alt="{e(cat)} illustration"></figure>'
    elif lst:
        f, lst = lst[0], lst[1:]
        lead = f"""<a class="feature" href="/{f['slug']}/"><img src="{e(img_of(f))}" alt="{e(f.get('photoCaption') or f['title'])}">
<span class="label">{e(f['cat'])} · Newest</span><h2>{e(f['title'])}</h2><p>{e(f['dek'])}</p><small>{fdate(f['date'])} · {f['read']} min read</small></a>"""
    head = cat or "Latest posts"
    sub = f"Everything filed under {cat}." if cat else "Useful posts for everyday life: outdoors, home, tech, trades, saving money and more."
    chips = f'<a href="/" class="{"on" if not cat else ""}">All</a>' + "".join(
        f'<a href="/category/{cslug(c)}/" class="{"on" if cat == c else ""}">{c}</a>' for c in CATS)
    items = "".join(f"""<div class="item"><a class="thumb" href="/{p['slug']}/" aria-hidden="true" tabindex="-1"><img src="{e(img_of(p))}" alt="" loading="lazy"></a>
<div><span class="label" style="margin-top:0">{e(p['cat'])}</span><h2><a href="/{p['slug']}/">{e(p['title'])}</a></h2>
<p>{e(p['dek'])}</p><small>{fdate(p['date'])} · {p['read']} min read</small></div></div>""" for p in lst)
    if not items and not lead.startswith("<a"):
        items = '<div class="empty">Posts in this category are coming soon. New posts go up Monday, Wednesday and Friday.</div>'
    return f'<div class="feed-head"><h1>{e(head)}</h1><p>{e(sub)}</p></div><div class="chips">{chips}</div>{lead}{items}'


def home_main(posts):
    descriptions = {"Outdoors": "Make more room for time outside.", "Tech": "Make everyday technology easier.", "Trades": "Build skills and plan your next business step.", "Shopping": "Think through your next purchase.", "AI": "Use AI with a critical eye.", "Deals": "Find ways to spend less on everyday life.", "Travel": "Plan your next change of scenery."}
    cards = ""
    for c in CATS:
        count = sum(p["cat"] == c for p in posts)
        status = f"{count} guide" + ("s" if count != 1 else "") if count else "Guides coming soon"
        cards += f'<a class="topic" href="/category/{cslug(c)}/"><img src="{cat_img(c)}" alt="" loading="lazy"><div><h3>{c}</h3><p>{descriptions[c]}</p><small>{status}</small></div></a>'
    feed = feed_main(posts)
    feed = feed.replace('<h1>Latest posts</h1>', '<h2>Latest guides</h2>')
    start = feed.index('<div class="chips">')
    end = feed.index('</div>', start) + len('</div>')
    feed = feed[:start] + feed[end:]
    return f"""<section class="welcome"><span class="eyebrow">A little know-how goes a long way</span>
<h1>Live smarter.<br>Spend less.<br><em>Explore more.</em></h1>
<p>Practical guides for saving money, learning useful skills, and making more room for adventure. Start with one small step.</p>
<a class="sub-btn" href="#latest">Find your next guide</a>
<div class="field-note">From everyday savings to time outside. Stay curious. Get resourceful.</div></section>
<section class="topics" aria-labelledby="topics-title"><h2 id="topics-title">What are you figuring out today?</h2><div class="topic-grid">{cards}</div></section>
<section class="resource"><span class="eyebrow">Start with your everyday spending</span><h2>Put your subscriptions on paper.</h2><p>Use the Subscription Audit Checklist to review recurring charges and decide what to keep before the next renewal.</p><a class="sub-btn" href="{DEAL[1]}" target="_blank" rel="noopener">View the checklist on Gumroad ↗</a></section>
<section id="latest">{feed}</section>"""


def post_main(p):
    photo = ""
    if p.get("photo"):
        cap = f'<figcaption>{e(p["photoCaption"])}</figcaption>' if p.get("photoCaption") else ""
        photo = f'<figure><img src="{e(p["photo"])}" alt="{e(p.get("photoCaption") or p["title"])}">{cap}</figure>'
    tags = "".join(f"<span>{e(t)}</span>" for t in p.get("tags", []))
    return f"""<article>
<div class="crumb"><a href="/">Home</a> » <a href="/category/{cslug(p['cat'])}/">{e(p['cat'])}</a></div>
<span class="label">{e(p['cat'])}</span>
<h1>{e(p['title'])}</h1>
<div class="meta">{fdate(p['date'])} · {p['read']} minute read · Filed under <a href="/category/{cslug(p['cat'])}/">{e(p['cat'])}</a></div>
{photo}
{p['body']}
<div class="next"><b>Your one next step</b>{e(p['next'])}</div>
<div class="tags">{tags}</div>
</article>"""


def write(path, text):
    f = ROOT / path.strip("/") / "index.html" if not path.endswith(".xml") and not path.endswith(".txt") and not path.endswith(".json") else ROOT / path.strip("/")
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text, encoding="utf-8")


def main():
    posts = load_posts()
    for p in posts:
        assert p["cat"] in CATS, f'{p["slug"]}: unknown category {p["cat"]}'
    write("/", page(f"{SITE_NAME} — {TAGLINE}", "Practical guides, thoughtful finds, and free planning tools from SimplyBre, a Minnesota mom of two figuring it out one useful thing at a time.",
                    "/", home_main(posts), sidebar(posts)))
    for c in CATS:
        write(f"/category/{cslug(c)}/", page(f"{c} — {SITE_NAME}", f"{c} posts from {SITE_NAME}: useful posts for everyday life.",
                                             f"/category/{cslug(c)}/", feed_main(posts, c), sidebar(posts), active=c, image=cat_img(c)))
    for p in posts:
        seasonal_head = '<link rel="stylesheet" href="/assets/christmas.css">' if p.get("series") == "Christmas" else ""
        ld = json.dumps({"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "datePublished": p["date"],
                         "author": {"@type": "Person", "name": "SimplyBre", "url": SITE_URL + "/about/"}, "description": p["dek"],
                         "mainEntityOfPage": f"{SITE_URL}/{p['slug']}/"})
        write(f"/{p['slug']}/", page(f"{p.get('seoTitle',p['title'])} — {SITE_NAME}", p["dek"], f"/{p['slug']}/", post_main(p), sidebar(posts, p),
                                     active=p["cat"], image=img_of(p), extra_head=seasonal_head + f'<meta property="og:type" content="article"><script type="application/ld+json">{ld}</script>'))
    write("/christmas-gift-guides/", page("Christmas Gift Guides 2026 — Wild & Resourceful", "Christmas gift ideas from SimplyBre: tech gifts, toys, and practical ways to compare your holiday shopping options.", "/christmas-gift-guides/", christmas_main(posts), "", extra_head='<link rel="stylesheet" href="/assets/christmas.css">'))
    write("/search/", page(f"Search — {SITE_NAME}", "Search posts on Wild & Resourceful.", "/search/",
                           '<div class="feed-head"><h1 id="sh">Search</h1><p id="sc"></p></div><div id="results"></div>', sidebar(posts),
                           extra_head='<meta name="robots" content="noindex">'))
    for slug, title, description in [
        ("about", "Meet SimplyBre", "Meet SimplyBre, a Minnesota mom of two creating practical checklists, planners, and guides for everyday life."),
        ("contact", "Get in touch", "Contact SimplyBre at Wild & Resourceful with questions, suggestions, or feedback."),
        ("disclosure", "Affiliate disclosure", "How affiliate links and digital products support Wild & Resourceful."),
        ("privacy", "Privacy", "How Wild & Resourceful handles email, newsletter subscriptions, and website services.")]:
        content = (SRC / "pages" / f"{slug}.html").read_text(encoding="utf-8")
        write(f"/{slug}/", page(f"{title} — {SITE_NAME}", description, f"/{slug}/", content, ""))
    idx = [{"slug": p["slug"], "title": p["title"], "dek": p["dek"], "cat": p["cat"], "date": fdate(p["date"]), "read": p["read"], "img": img_of(p),
            "text": re.sub(r"<[^>]+>", " ", p["body"]) + " " + " ".join(p.get("tags", []))} for p in posts]
    write("/posts.json", json.dumps(idx))
    urls = ["/", "/christmas-gift-guides/", "/about/", "/contact/", "/privacy/", "/disclosure/"] + [f"/category/{cslug(c)}/" for c in CATS] + [f"/{p['slug']}/" for p in posts]
    write("/sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
          "".join(f"<url><loc>{SITE_URL}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    write("/robots.txt", f"User-agent: *\nDisallow: /_src/\nDisallow: /search/\nSitemap: {SITE_URL}/sitemap.xml\n")
    print(f"Built {len(posts)} posts, {len(CATS)} categories.")


# Full makeover templates. Article source content and URLs remain unchanged.
PHOTO = lambda c: f"/assets/photos/{c.lower()}.jpg"
DESCS = {"Outdoors":"Fresh air. New skills. A little more adventure.", "Tech":"Everyday technology, made a little easier.", "Trades":"Practical skills for the work you want to do.", "Shopping":"Buy thoughtfully. Make your money go further.", "AI":"Useful tools. Better questions. A critical eye.", "Deals":"Small changes that leave more in your pocket.", "Travel":"More experiences. Less overcomplicating."}
OLD_POST_MAIN = post_main

def post_main(p):
    content = OLD_POST_MAIN(p).replace('<article>', '<article class="reading">').replace('<div class="meta">', '<div class="meta">By <a href="/about/">SimplyBre</a> · ')
    if p.get("series") == "Christmas":
        content = content.replace('<span class="label">', '<a class="seasonal-crumb" href="/christmas-gift-guides/">← Christmas Gift Guides</a><span class="label">', 1)
    return content


def card(p):
    return f'<a class="story" href="/{p["slug"]}/"><div class="story-photo"><img src="{e(p.get("cover") or PHOTO(p["cat"]))}" alt="" loading="lazy"><span>{p.get("series", p["cat"])}</span></div><div class="story-copy"><small>{fdate(p["date"])} · {p["read"]} min read</small><h3>{e(p["title"])}</h3><p>{e(p["dek"])}</p><b>Read the guide <span aria-hidden="true">↗</span></b></div></a>'

def newsletter():
    return '<section class="newsletter" id="subscribe"><div><span class="eyebrow">A little resourcefulness in your inbox</span><h2>Good ideas. More possibilities.</h2><p>New guides, useful finds, and practical ways to make everyday life work a little better.</p></div><div class="newsletter-form"><div class="ml-embedded" data-form="0EYfuG"></div><p class="signup-note">Free to join. Unsubscribe whenever you like. <a href="/privacy/">Privacy details</a>.</p><noscript><p>Turn on JavaScript to load the signup form, or <a href="/contact/">contact SimplyBre</a> for help.</p></noscript></div></section>'


def page(title, desc, path, main, side, active=None, extra_head="", image="/assets/photos/hero.jpg"):
    home = path == "/"
    seasonal = "/assets/christmas.css" in extra_head
    nav = ''.join(f'<a href="/category/{cslug(c)}/" {"aria-current=page" if active == c else ""}>{c}</a>' for c in CATS)
    nav = '<a class="christmas-nav" href="/christmas-gift-guides/">Christmas gifts</a>' + nav
    content = main if home else f'<div class="wrap inner-layout"><main id="main">{main}</main>{"<aside>"+side+"</aside>" if side else ""}</div>'
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{SITE_URL}{path}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{SITE_URL}{path}"><meta property="og:image" content="{SITE_URL}{image}"><meta property="og:site_name" content="Wild &amp; Resourceful"><meta name="twitter:card" content="summary_large_image">{extra_head}<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;0,6..72,600;1,6..72,400&display=swap" rel="stylesheet"><link rel="stylesheet" href="/assets/site.css"></head><body class="{('home' if home else 'interior') + (' christmas-theme' if seasonal else '')}"><a class="skip-link" href="#main">Skip to content</a><div class="announcement">A curious mind. A capable life. A little more wild.</div><header class="header"><div class="wrap masthead"><a class="brand" href="/">Wild <i>&amp;</i> Resourceful<span>LIVE SMARTER. WANDER FURTHER.</span></a><div class="header-actions"><a href="/about/">Our story</a><a class="button small" href="#subscribe">Join the newsletter ↗</a></div></div><div class="nav-line"><div class="wrap navigation"><nav aria-label="Explore topics">{nav}</nav><form class="search" action="/search/" role="search"><input type="search" name="q" aria-label="Search guides" placeholder="Find something useful"><button aria-label="Search" type="submit">⌕</button></form></div></div></header>{content}<div class="wrap">{newsletter()}</div><footer><div class="wrap footer-grid"><div><a class="brand" href="/">Wild <i>&amp;</i> Resourceful</a><p>A little know-how.<br>A lot more possibility.</p></div><div><h2>Explore</h2><a href="/category/outdoors/">Outdoors</a><a href="/category/trades/">Trades &amp; business</a><a href="/category/ai/">AI &amp; everyday tech</a></div><div><h2>Make yourself at home</h2><a href="/christmas-gift-guides/">Christmas gift guides</a><a href="/about/">Our story</a><a href="/contact/">Contact</a><a href="/privacy/">Privacy</a><a href="/disclosure/">Affiliate disclosure</a><a href="/#resources">Resources</a><a href="/#latest">Latest guides</a></div><div><h2>Elsewhere</h2><p class="affiliate-note">I may earn a commission when you buy through my affiliate links. As an Amazon Associate I earn from qualifying purchases.</p>{''.join(f'<a href="{u}" target="_blank" rel="noopener">{n} ↗</a>' for _,n,u,_ in LINKS)}</div></div><div class="wrap footer-bottom"><span>© {datetime.date.today().year} Wild &amp; Resourceful</span><span>Live smarter. Spend less. Explore more.</span></div></footer><script src="/assets/site.js" defer></script><script src="/assets/mailerlite.js" defer></script></body></html>"""

def sidebar(posts, current=None):
    others=[p for p in posts if p is not current][:3]
    return '<section class="side-note"><span class="eyebrow">A resourceful read</span><h2>One small step can change your everyday.</h2><p>Pick up a useful skill, rethink a recurring expense, or try something new.</p><a class="text-link" href="/#resources">Explore resources ↗</a></section><section class="side-stories"><h2>Keep exploring</h2>'+''.join(f'<a href="/{p["slug"]}/"><span class="eyebrow">{p["cat"]}</span><h3>{e(p["title"])}</h3></a>' for p in others)+'</section>'

def home_main(posts):
    topics=''.join(f'<a class="category-tile" href="/category/{cslug(c)}/"><img src="{PHOTO(c)}" alt="" loading="lazy"><div><h3>{c}</h3><span>{"Explore guides" if any(p["cat"]==c for p in posts) else "In the works"} ↗</span></div></a>' for c in ["Outdoors","Tech","Trades","Shopping","Deals","Travel"])
    return f"""<main id="main"><section class="hero"><img class="hero-image" src="/assets/photos/hero.jpg" alt="A quiet lake beneath forested mountains in soft morning light" fetchpriority="high"><div class="hero-shade"></div><div class="wrap hero-content"><span class="eyebrow">For a life that's a little more your own</span><h1>Live smarter.<br>Spend less.<br><em>Explore more.</em></h1><p>Practical know-how for curious women.<br>From everyday savings to your next adventure.</p><a class="button light" href="#latest">Find your next good idea <span>↗</span></a></div><span class="hero-caption">LESS OVERWHELM. MORE POSSIBILITY.</span></section><div class="belief-strip"><span>Stay curious.</span><span>Learn something useful.</span><span>Make room for adventure.</span></div><section class="wrap christmas-entry"><div><span class="eyebrow">A little holiday resourcefulness</span><h2>Good gifts. Less guesswork.</h2><p>Explore SimplyBre’s Christmas gift guides.</p></div><a class="button" href="/christmas-gift-guides/">Find a Christmas gift ↗</a></section><section class="wrap section topics"><div class="section-heading"><div><span class="eyebrow">Follow your curiosity</span><h2>A little bit of everything.<br><em>Something just for you.</em></h2></div><p>Useful ideas for the many things you do.<br>Choose where you want to begin.</p></div><div class="category-grid">{topics}</div><a class="text-link ai-link" href="/category/ai/">Looking for AI? Explore practical AI guides →</a></section><section class="latest-section" id="latest"><div class="wrap section"><div class="section-heading"><div><span class="eyebrow">Fresh from the journal</span><h2>Your next “I can do that.”</h2></div><span class="quiet">Real questions. Practical next steps.</span></div><div class="stories-grid">{''.join(card(p) for p in posts[:3])}</div><details class="more-guides"><summary>More from the journal <span>＋</span></summary><div class="stories-grid">{''.join(card(p) for p in posts[3:])}</div></details></div></section><section class="wrap section resource-section resource-simple" id="resources"><div class="resource-copy"><span class="eyebrow">Small tool. Useful starting point.</span><h2>A little less spending.<br><em>A little more breathing room.</em></h2><p>Those little monthly charges add up. Take a closer look at what you're paying for with the Subscription Audit Checklist.</p><p>A simple place to start when you want your money to go further.</p><a class="button" href="{DEAL[1]}" target="_blank" rel="noopener">Explore the checklist ↗</a><small>Available on Gumroad · View download details there</small></div></section><section class="about-section" id="our-story"><div class="wrap about-grid"><div class="about-photo"><img src="/assets/photos/outdoors.jpg" alt="Forest and granite mountains in warm sunlight" loading="lazy"><span>A little more wild.</span></div><div><span class="eyebrow">Welcome to Wild &amp; Resourceful</span><h2>You don't have to have<br><em>it all figured out.</em></h2><p>I'm SimplyBre, a Minnesota mom of two, figuring it out one useful thing at a time.</p><p>After almost ten years at home with my kids, I'm learning UX design, writing romantasy, and building simple digital tools for real life — checklists, planners, and guides that actually help regular moms get through the week.</p><p>That's Wild &amp; Resourceful: a mom figuring it out, and sharing what works.</p><a class="text-link" href="/about/">A little more about me →</a></div></div></section></main>"""

def feed_main(posts, cat=None):
    selected=[p for p in posts if not cat or p["cat"]==cat]
    title=cat or "The journal"
    photo=PHOTO(cat or "outdoors")
    body='<div class="stories-grid category-stories">'+''.join(card(p) for p in selected)+'</div>' if selected else '<div class="empty"><span class="eyebrow">A new trail is taking shape</span><h2>Good things are in the works.</h2><p>There are no guides in this category yet. In the meantime, find a useful starting point in the journal.</p><a class="button" href="/#latest">Explore the latest guides ↗</a></div>'
    return f'<div class="category-hero"><img src="{photo}" alt=""><div><a class="crumb" href="/">Home / The journal</a><h1>{title}</h1><p>{DESCS.get(cat,"Practical know-how for a more resourceful life.")}</p></div></div>{body}'

def christmas_main(posts):
    guides = [p for p in posts if p.get("series") == "Christmas"]
    cards = ''.join(card(p) for p in guides)
    return f"""<section class="christmas-hero"><span class="eyebrow">Christmas 2026 · SimplyBre's gift notebook</span><h1>Good gifts.<br><em>A little less guesswork.</em></h1><p>Tech for the everyday. Toys for their kind of play. Practical guides to help you choose something that fits.</p><a class="button" href="#christmas-guides">Explore the gift guides ↓</a><span class="christmas-stars" aria-hidden="true">✦</span></section><section class="christmas-intro"><h2>Start with who you're shopping for.</h2><p>A useful gift starts with the person opening it. Compare the options, check the details, and leave room in the budget for what matters to your family.</p></section><section id="christmas-guides"><div class="section-heading"><div><span class="eyebrow">Ready to browse</span><h2>The Christmas gift guides</h2></div></div><div class="stories-grid christmas-guides">{cards}</div></section><section class="christmas-next"><span class="eyebrow">Next in the gift notebook</span><h2>Toys &amp; games</h2><p>A closer look at Amazon's toy bestsellers, with a dated ranking snapshot and things to check before you buy.</p><span class="coming-label">In preparation</span></section>"""



# Launch-ready navigation, directories and browser-only tools.
ACTIVE_CATS = []
ORIGINAL_MAIN = main


def newsletter():
    return '''<section class="newsletter" id="subscribe" aria-labelledby="newsletter-title"><div><span class="eyebrow">From one mom figuring it out to another</span><h2 id="newsletter-title">Useful things.<br>A little less overwhelm.</h2><p>Get new guides, practical tools, and useful finds from SimplyBre.</p><p>Need something today? The <a href="/tools/campground-checklist/">free campground checklist</a> and <a href="/tools/christmas-gift-planner/">gift planner</a> are ready to use—no signup needed.</p></div><div class="newsletter-form"><p class="form-title">Join the Wild &amp; Resourceful newsletter</p><div class="ml-embedded" data-form="0EYfuG"></div><p class="signup-note">Free to join. Unsubscribe whenever you like. <a href="/privacy/">Privacy details</a>.</p><noscript><p>Turn on JavaScript to load the signup form, or <a href="/contact/">contact SimplyBre</a> for help.</p></noscript></div></section>'''


def page(title, desc, path, main, side, active=None, extra_head="", image="/assets/photos/hero.jpg"):
    home = path == "/"
    seasonal = "/assets/christmas.css" in extra_head
    current = lambda u: ' aria-current="page"' if path == u else ''
    primary = [("/blog/", "Read"), ("/shop/", "Shop"), ("/tools/", "Free tools"), ("/christmas-gift-guides/", "Christmas gifts"), ("/about/", "Meet SimplyBre")]
    nav = ''.join(f'<a href="{u}"{current(u)}>{label}</a>' for u, label in primary)
    content = main if home else f'<div class="wrap inner-layout{" full-width" if not side else ""}"><main id="main">{main}</main>{"<aside>"+side+"</aside>" if side else ""}</div>'
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{SITE_URL}{path}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{SITE_URL}{path}"><meta property="og:image" content="{SITE_URL}{image}"><meta property="og:site_name" content="Wild &amp; Resourceful"><meta name="twitter:card" content="summary_large_image">{extra_head}<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;0,6..72,600;1,6..72,400&display=swap" rel="stylesheet"><link rel="stylesheet" href="/assets/site.css"><link rel="stylesheet" href="/assets/launch.css"></head><body class="{('home' if home else 'interior') + (' christmas-theme' if seasonal else '')}"><a class="skip-link" href="#main">Skip to content</a><div class="announcement">Real life. Useful ideas. A little more resourceful.</div><header class="header"><div class="wrap masthead"><a class="brand" href="/">Wild <i>&amp;</i> Resourceful<span>ONE USEFUL THING AT A TIME.</span></a><div class="header-actions"><a class="button small" href="#subscribe">Get the good stuff ↗</a></div></div><div class="nav-line"><div class="wrap navigation"><button class="menu-toggle" aria-expanded="false" aria-controls="site-menu" type="button">Menu <span aria-hidden="true">☰</span></button><nav id="site-menu" aria-label="Main navigation">{nav}</nav><form class="search" action="/search/" role="search"><input type="search" name="q" aria-label="Search guides and tools" placeholder="Search guides &amp; tools"><button aria-label="Search" type="submit">⌕</button></form></div></div></header>{content}<div class="wrap">{newsletter()}</div><footer><div class="wrap footer-grid"><div><a class="brand" href="/">Wild <i>&amp;</i> Resourceful</a><p>A Minnesota mom of two.<br>Figuring it out, and sharing what works.</p></div><div><h2>Find your next useful thing</h2><a href="/blog/">All articles</a><a href="/shop/">Shop &amp; useful finds</a><a href="/tools/">Free tools</a><a href="/christmas-gift-guides/">Christmas gifts</a>{''.join(f'<a href="/category/{cslug(c)}/">{e(c)}</a>' for c in ACTIVE_CATS)}</div><div><h2>Make yourself at home</h2><a href="/about/">Meet SimplyBre</a><a href="/contact/">Contact</a><a href="/privacy/">Privacy</a><a href="/disclosure/">Affiliate disclosure</a></div><div><h2>Elsewhere</h2><p class="affiliate-note">I may earn a commission when you buy through my affiliate links. As an Amazon Associate I earn from qualifying purchases.</p>{''.join(f'<a href="{u}" target="_blank" rel="noopener">{n} ↗</a>' for _,n,u,_ in LINKS)}</div></div><div class="wrap footer-bottom"><span>© 2026 Wild &amp; Resourceful</span><span>One useful thing at a time.</span></div></footer><script src="/assets/site.js" defer></script><script src="/assets/mailerlite.js" defer></script></body></html>'''


def sidebar(posts, current=None):
    others = [p for p in posts if p is not current]
    if current:
        others.sort(key=lambda p: (p.get("series") == current.get("series") if current.get("series") else False, p["cat"] == current["cat"]), reverse=True)
    tool = '/tools/campground-checklist/' if current and current['cat'] == 'Outdoors' else '/tools/christmas-gift-planner/' if current and current.get('series') == 'Christmas' else '/tools/'
    return f'<section class="side-note"><span class="eyebrow">Put it into practice</span><h2>A small tool.<br>A useful next step.</h2><p>Make a plan you can use today. Free, printable, and no signup needed.</p><a class="text-link" href="{tool}">Explore free tools ↗</a></section><section class="side-stories"><h2>Keep exploring</h2>'+''.join(f'<a href="/{p["slug"]}/"><span class="eyebrow">{e(p.get("series",p["cat"]))}</span><h3>{e(p["title"])}</h3></a>' for p in others[:3])+'</section>'


def tool_cards():
    return '''<div class="tool-cards"><a class="tool-card" href="/tools/campground-checklist/"><span class="eyebrow">For your next weekend away</span><span class="paper-mark" aria-hidden="true">✓</span><h3>The campground<br>packing checklist</h3><p>Food, extra clothes, swimming gear, and the last things to check before you leave.</p><b>Build your checklist ↗</b></a><a class="tool-card gift-tool-card" href="/tools/christmas-gift-planner/"><span class="eyebrow">For a little less December chaos</span><span class="paper-mark" aria-hidden="true">✦</span><h3>The Christmas<br>gift planner</h3><p>Keep people, ideas, budgets, and what’s already wrapped in one place.</p><b>Start your gift list ↗</b></a></div>'''


def home_main(posts):
    return f'''<main id="main"><section class="launch-hero wrap"><div class="launch-hero-copy"><span class="eyebrow">Hi, I’m SimplyBre. Welcome to my little corner.</span><h1>Real life.<br>Useful things.<br><em>A little more wild.</em></h1><p>I’m a Minnesota mom of two, figuring it out one useful thing at a time. Here you’ll find practical guides, thoughtful finds, and simple tools to help the week feel a little more manageable.</p><a class="button" href="/tools/">Find a free tool ↗</a><a class="text-link" href="/blog/">Or settle in with a good guide →</a></div><div class="launch-hero-photo"><img src="/assets/photos/hero.jpg" alt="A lakeside cabin beneath forested mountains" fetchpriority="high" width="1600" height="1200"><span>The useful. The everyday. The little adventures.</span></div></section><section class="wrap christmas-entry"><div><span class="eyebrow">The Christmas gift notebook</span><h2>Good gifts. Less guesswork.</h2><p>For teens, tech lovers, and the people who are hard to shop for.</p></div><a class="button" href="/christmas-gift-guides/">Browse Christmas gifts ↗</a></section><section class="latest-section" id="latest"><div class="wrap section"><div class="section-heading"><div><span class="eyebrow">Fresh from the journal</span><h2>A useful place to start.</h2></div><a class="text-link" href="/blog/">Read all the articles →</a></div><div class="stories-grid">{''.join(card(p) for p in posts[:3])}</div></div></section><section class="wrap section" id="resources"><div class="section-heading"><div><span class="eyebrow">No signup. No extra tabs.</span><h2>A little less keeping<br><em>everything in your head.</em></h2></div><p>Free tools you can use right here,<br>then print and take with you.</p></div>{tool_cards()}</section><section class="wrap launch-shop-band"><div><span class="eyebrow">Made by me. Found for you.</span><h2>Practical products.<br>Thoughtful finds.</h2><p>Browse my digital-product shop, explore gift guides, or take a look at my Amazon finds.</p></div><a class="button" href="/shop/">Explore the shop ↗</a></section><section class="wrap section topic-directory"><div class="section-heading"><div><span class="eyebrow">Follow what interests you</span><h2>There’s more to explore.</h2></div></div><div class="topic-links">{''.join(f'<a href="/category/{cslug(c)}/"><span>{e(c)}</span><small>{sum(p["cat"]==c for p in posts)} '+('guide' if sum(p['cat']==c for p in posts)==1 else 'guides')+' ↗</small></a>' for c in ACTIVE_CATS)}</div></section><section class="about-section"><div class="wrap launch-about"><span class="eyebrow">One mom, a lot of curiosity</span><h2>You don’t have to have<br><em>it all figured out.</em></h2><p>After almost ten years at home with my kids, I’m learning UX design, writing romantasy, and building simple digital tools for real life. Wild &amp; Resourceful is where I share what I’m learning along the way.</p><a class="text-link" href="/about/">A little more about me →</a></div></section></main>'''


def feed_main(posts, cat=None):
    selected = [p for p in posts if not cat or p["cat"] == cat]
    title = cat or 'The journal'
    chips = '<div class="journal-topics"><a href="/blog/">All articles</a>'+''.join(f'<a href="/category/{cslug(c)}/">{e(c)}</a>' for c in ACTIVE_CATS)+'</div>'
    if not selected:
        return f'<section class="directory-intro"><span class="eyebrow">A useful detour</span><h1>{e(title)}</h1><p>Planning time away? Start with the family campground guide and packing tool.</p></section><div class="stories-grid">{card(next(p for p in posts if p["cat"]=="Outdoors"))}</div><p><a class="text-link" href="/tools/campground-checklist/">Use the free campground checklist →</a></p>'
    return f'<section class="directory-intro"><span class="eyebrow">The Wild &amp; Resourceful journal</span><h1>{e(title)}</h1><p>{e(DESCS.get(cat,"Practical reads for everyday life, useful skills, and your next little adventure."))}</p></section>{chips}<div class="stories-grid journal-grid">'+''.join(card(p) for p in selected)+'</div>'


def christmas_main(posts):
    guides = [p for p in posts if p.get("series") == "Christmas"]
    return f'''<section class="christmas-hero"><span class="eyebrow">Christmas 2026 · SimplyBre’s gift notebook</span><h1>Good gifts.<br><em>A little less guesswork.</em></h1><p>For teens, tech lovers, readers, and the people whose wish lists just say “I don’t know.” Start with their interests and make it your own.</p><a class="button" href="#christmas-guides">Explore the gift guides ↓</a><span class="christmas-stars" aria-hidden="true">✦</span></section><section class="christmas-intro"><h2>Start with who you’re shopping for.</h2><p>Compare the ideas, check the details, and leave room in the budget for what matters to your family. Product photos and shopping links are inside each guide.</p><a class="text-link" href="/tools/christmas-gift-planner/">Keep your ideas in the free gift planner →</a></section><section id="christmas-guides"><div class="stories-grid christmas-guides">{''.join(card(p) for p in guides)}</div></section>'''


def tools_main():
    return '<section class="directory-intro"><span class="eyebrow">A little help for real life</span><h1>Small tools.<br><em>More breathing room.</em></h1><p>Simple planners and checklists to use in your browser or print. Free, with no account or email required.</p></section>'+tool_cards()+'<p class="tool-footnote">These tools keep your changes only while this page stays open. Print your list to keep a copy. Nothing you type in these tools is sent to Wild &amp; Resourceful.</p>'


def digital_product_card(p):
    return f'<article class="digital-product" id="product-{e(p["slug"])}"><a class="digital-cover" href="{e(p["url"])}" target="_blank" rel="noopener" aria-label="View {e(p["name"])} on Gumroad"><img src="{e(p["image"])}" alt="{e(p["name"])} product cover" loading="lazy"></a><div class="digital-copy"><span class="eyebrow">{e(p["category"])}</span><h3>{e(p["name"])}</h3><p>{e(p["dek"])}</p><a class="text-link" href="{e(p["url"])}" target="_blank" rel="noopener">View product on Gumroad ↗</a></div></article>'


def shop_main(posts):
    products=json.loads((SRC/'products.json').read_text(encoding='utf-8'))
    groups=''.join(f'<section class="product-group" aria-labelledby="group-{i}"><h2 id="group-{i}">{e(group)}</h2><div class="digital-grid">'+''.join(digital_product_card(p) for p in products if p['category']==group)+'</div></section>' for i,group in enumerate(['Everyday life','Work & business','Learning & curiosity']))
    gifts=[p for p in posts if p.get('series')=='Christmas']
    return f'''<section class="directory-intro"><span class="eyebrow">A useful little shop</span><h1>Made by me.<br><em>Found for you.</em></h1><p>Planners for busy weeks. Practical tools for your work. A little help with the things you’re figuring out.</p><div class="journal-topics"><a href="#digital-products">Digital products</a><a href="/tools/">Free browser tools</a><a href="#shopping-guides">Shopping guides</a></div></section><section id="digital-products"><p class="shop-note">These are my published digital products. Each link opens the product’s Gumroad page, where you can see the current price, included files, requirements, and checkout details.</p>{groups}<a class="text-link" href="https://wildandresourceful.gumroad.com" target="_blank" rel="noopener">Browse my full Gumroad shop ↗</a></section><section class="shop-free-band"><h2>Want to try something free?</h2><p>Build a campground packing checklist or Christmas gift list right here, then print it.</p><a class="button" href="/tools/">Explore free tools ↗</a></section><section class="section" id="shopping-guides"><div class="section-heading"><div><span class="eyebrow">Thoughtful finds</span><h2>Shop with a little context.</h2></div></div><p>Some products below are researched ideas or wish-list picks. Each guide explains what I’ve used and what I haven’t. I may earn a commission through affiliate links. As an Amazon Associate I earn from qualifying purchases.</p><div class="stories-grid">{''.join(card(p) for p in gifts)}</div><p><a class="text-link" href="https://link.amazon/B0ajHIUrO" target="_blank" rel="sponsored noopener">Browse my Amazon storefront ↗</a></p><p><a class="text-link" href="/family-campground-packing-list/">See our campground essentials →</a></p></section>'''


def main():
    global ACTIVE_CATS
    posts = load_posts()
    ACTIVE_CATS = [c for c in CATS if any(p['cat']==c for p in posts)]
    ORIGINAL_MAIN()
    # Rewrite the category pages without unrelated sidebars or empty navigation destinations.
    for cat in CATS:
        noindex = '<meta name="robots" content="noindex,follow">' if cat not in ACTIVE_CATS else ''
        write(f'/category/{cslug(cat)}/', page(f'{cat} guides — {SITE_NAME}',DESCS[cat],f'/category/{cslug(cat)}/',feed_main(posts,cat),'',extra_head=noindex))
    extras=[('/blog/','The journal — Wild & Resourceful','Browse practical articles about family camping, useful technology, saving money, small business, and thoughtful shopping.',feed_main(posts)),('/tools/','Free planners & checklists — Wild & Resourceful','Free printable tools for family camping and Christmas gift planning. Use them in your browser, with no signup required.',tools_main()),('/shop/','Shop & useful finds — Wild & Resourceful','Explore SimplyBre’s digital products, free tools, Amazon finds, and Christmas shopping guides.',shop_main(posts))]
    for path,title,desc,body in extras:
        write(path,page(title,desc,path,body,''))
    for slug,title,desc in [('campground-checklist','Family campground packing checklist','Build and print a free family campground packing checklist, with room for swimming gear, fishing supplies, clothes, food, and your own extras.'),('christmas-gift-planner','Christmas gift planner','Plan Christmas gifts, track budgets and purchases, and print your list with this free gift planner. No signup needed.')]:
        path=f'/tools/{slug}/'
        body=(SRC/'tools'/f'{slug}.html').read_text(encoding='utf-8')
        write(path,page(f'{title} — {SITE_NAME}',desc,path,body,'',extra_head='<script src="/assets/tools.js" defer></script>'))
    missing='<section class="directory-intro not-found"><span class="eyebrow">A small detour · 404</span><h1>That page wandered off.</h1><p>The link may have changed, or the address may have a typo. There’s still plenty to explore.</p><a class="button" href="/">Back to the homepage ↗</a><a class="text-link" href="/blog/">Browse the journal →</a><a class="text-link" href="/tools/">Find a free tool →</a></section>'
    (ROOT/'404.html').write_text(page('Page not found — Wild & Resourceful','Find a useful new starting point at Wild & Resourceful.','/404/',missing,'',extra_head='<meta name="robots" content="noindex">'),encoding='utf-8')
    index=json.loads((ROOT/'posts.json').read_text(encoding='utf-8'))
    for slug,title,dek in [('tools/campground-checklist','Free campground packing checklist','Build and print a family camping checklist.'),('tools/christmas-gift-planner','Free Christmas gift planner','Track gift ideas, budgets, purchases, and wrapping.')]:
        index.append(dict(slug=slug,title=title,dek=dek,cat='Free tools',date='',read=0,img='/assets/photos/family-campground-packing-list.jpg' if 'campground' in slug else '/assets/photos/christmas-tech-gift-ideas.jpg',text=dek))
    for product in json.loads((SRC/'products.json').read_text(encoding='utf-8')):
        index.append(dict(slug='shop',url='/shop/#product-'+product['slug'],title=product['name'],dek=product['dek'],cat='Digital products',date='',read=0,img=product['image'],text=product['category']+' '+product['dek']))
    write('/posts.json',json.dumps(index))
    sitemap=(ROOT/'sitemap.xml').read_text(encoding='utf-8')
    for c in CATS:
        if c not in ACTIVE_CATS:
            sitemap=sitemap.replace(f'<url><loc>{SITE_URL}/category/{cslug(c)}/</loc></url>\n','')
    added=['/blog/','/shop/','/tools/','/tools/campground-checklist/','/tools/christmas-gift-planner/']
    sitemap=sitemap.replace('</urlset>',''.join(f'<url><loc>{SITE_URL}{u}</loc></url>\n' for u in added)+'</urlset>')
    write('/sitemap.xml',sitemap)
    print('Launch pages, two free tools, search entries and 404 page built.')


if __name__ == "__main__":
    main()
