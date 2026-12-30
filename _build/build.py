# -*- coding: utf-8 -*-
"""Generate the Komodo and Ko website (English at the root, Indonesian in /id/).

Usage:  python _build/build.py
Edit text in content_main.py / content_dest.py, then run this again.
"""
import html
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import re  # noqa: E402
from content_dest import DESTINATIONS, DEST_HEADINGS, REGIONS  # noqa: E402
from content_offers import OFFERS, POINTS_TITLE, SEE_TITLE  # noqa: E402
from content_boats import BOAT_DETAILS  # noqa: E402
from content_main import (  # noqa: E402
    ABOUT, CONTACT, ENQUIRY, FLEET, HELICOPTER_FLEET, HOME, PACKAGES, PRIVACY, SERVICES, UI,
)

ROOT = Path(__file__).resolve().parent.parent
SITE_URL = "https://komodoandko.com"
LANGS = ("en", "id")
FONTS = ("https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600"
         "&family=Lato:ital,wght@0,400;0,700;1,400;1,700"
         "&family=Work+Sans:wght@400;500;600;700&display=swap")
WORDMARK = '<span class="brand-word">KOMODO AND KO</span>'


def esc(s):
    return html.escape(s, quote=True)


def clean_url(p):
    """Strip the .html a page is built as off the URL we link to — the live site
    (see .htaccess) serves foo.html for a request to /foo, and foo/index.html for
    a request to /foo/, so every internal link can just read clean."""
    if p == "index.html":
        return ""
    if p.endswith("/index.html"):
        return p[: -len("index.html")]  # keeps the trailing slash
    if p.endswith(".html"):
        return p[: -len(".html")]
    return p


class Page:
    """Knows the current language and where the page sits, so it can build relative links."""

    def __init__(self, lang, path):
        self.lang, self.path = lang, path
        depth = path.count("/")
        self.up_lang = "../" * depth
        self.up_site = "../" * (depth + (lang == "id"))

    def t(self, v):
        return v[self.lang] if isinstance(v, dict) else v

    def link(self, p):
        return self.up_lang + clean_url(p) or "."

    def asset(self, p):
        return self.up_site + "assets/" + p

    def other_lang(self):
        return self.up_site + ("id/" if self.lang == "en" else "") + clean_url(self.path) or "."


def pic_style(pg, kind, slug, pic):
    """Real photo if assets/img/<kind>/<slug>.jpg exists, otherwise a crop of a stand-in photo."""
    for ext in ("jpg", "jpeg", "webp", "png"):
        f = ROOT / "assets" / "img" / kind / f"{slug}.{ext}"
        if f.exists():
            rel = f"img/{kind}/{slug}.{ext}"
            return f"background-image:url('{pg.asset(rel)}?v={ver(rel)}');background-size:cover;background-position:center"
    src, pos, size = pic
    rel = f"img/{src}.jpg"
    return f"background-image:url('{pg.asset(rel)}?v={ver(rel)}');background-size:{size};background-position:{pos}"


WA_ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2'
           'a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1'
           'a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.8-1.4a.5.5 0 0 0 0-.5l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8'
           ' 11.9 11.9 0 0 0 4.6 4c1.7.7 2.4.8 3.2.7a2.8 2.8 0 0 0 1.8-1.3 2.3 2.3 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3z"/></svg>')
MAIL_ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="3" y="5" width="18" height="14"/>'
             '<path d="m3.5 6.5 8.5 6.5 8.5-6.5"/></svg>')
CHEV_L = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>'
CHEV_R = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>'
FLAG_GB = ('<svg class="flag" viewBox="0 0 60 36" aria-hidden="true"><rect width="60" height="36" fill="#00247d"/>'
           '<path d="M0 0L60 36M60 0L0 36" stroke="#fff" stroke-width="7"/><path d="M0 0L60 36M60 0L0 36" stroke="#cf142b" stroke-width="3"/>'
           '<path d="M30 0V36M0 18H60" stroke="#fff" stroke-width="12"/><path d="M30 0V36M0 18H60" stroke="#cf142b" stroke-width="6"/></svg>')
FLAG_ID = ('<svg class="flag" viewBox="0 0 60 36" aria-hidden="true"><rect width="60" height="18" fill="#ce1126"/>'
           '<rect y="18" width="60" height="18" fill="#fff"/></svg>')
ARROW_UR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg>'


# ---------------------------------------------------------------------------
# Shared layout
# ---------------------------------------------------------------------------
def lang_switch(pg):
    t = pg.t
    en = (f'<span>{FLAG_GB}EN</span>' if pg.lang == "en"
          else f'<a href="{pg.other_lang()}" hreflang="en" lang="en">{FLAG_GB}EN</a>')
    id_ = (f'<span>{FLAG_ID}ID</span>' if pg.lang == "id"
           else f'<a href="{pg.other_lang()}" hreflang="id" lang="id">{FLAG_ID}ID</a>')
    return f'<div class="lang" aria-label="{esc(t(UI["lang_label"]))}">{en}<i></i>{id_}</div>'


def service_own_page(s):
    """services/<slug>.html normally, but services/<slug>/index.html when at least
    one item has its own sub-page — otherwise that file would collide with the
    services/<slug>/ folder those sub-pages live in, once URLs drop the .html."""
    if any(f"{s['slug']}/{it[0]}" in OFFERS for it in s["items"]):
        return f"services/{s['slug']}/index.html"
    return f"services/{s['slug']}.html"


def offer_own_page(s, a):
    """services/<slug>/<item>.html normally, but services/<slug>/<item>/index.html when
    the item has named boats or helicopters of its own — otherwise that file would
    collide with the services/<slug>/<item>/ folder those pages live in, once URLs
    drop the .html."""
    if FLEET.get(f"{s['slug']}/{a}") or HELICOPTER_FLEET.get(f"{s['slug']}/{a}"):
        return f"services/{s['slug']}/{a}/index.html"
    return f"services/{s['slug']}/{a}.html"


def sub_href(pg, s, a):
    """Link to an offer's own page when it has one, otherwise to its anchor on the service page."""
    if f"{s['slug']}/{a}" in OFFERS:
        return pg.link(offer_own_page(s, a))
    return pg.link(service_own_page(s)) + "#" + a


def package_own_page(p):
    """packages/<slug>.html normally, but packages/<slug>/index.html when it has
    several durations — otherwise that file would collide with the
    packages/<slug>/ folder those duration pages live in, once URLs drop the .html."""
    if p.get("variants"):
        return f"packages/{p['slug']}/index.html"
    return f"packages/{p['slug']}.html"


def variant_href(pg, p, v):
    return pg.link(f"packages/{p['slug']}/{v['slug']}.html")


def nav(pg):
    t = pg.t
    svc_cols = []
    for s in SERVICES:
        subs = "" if s.get("steps") else "".join(
            f'<a class="sub" href="{sub_href(pg, s, a)}">{esc(t(n))}</a>' for a, n, _ in s["items"])
        svc_cols.append(f'<div><h4><a href="{pg.link(service_own_page(s))}">{esc(t(s["name"]))}</a></h4>{subs}</div>')
    pkg_links = "".join(f'<a class="sub" href="{pg.link(package_own_page(p))}">{esc(t(p["name"]))}</a>' for p in PACKAGES)
    dest_links = "".join(f'<a class="sub" href="{pg.link("destinations/index.html")}#{r["slug"]}">{esc(t(r["name"]))}</a>' for r in REGIONS)

    def cols_panel(intro, links, all_href, all_label):
        return (f'<div class="dd dd-cols"><div class="dd-in"><div class="dd-intro"><p>{esc(t(intro))}</p>'
                f'<a class="link" href="{all_href}">{esc(t(all_label))}</a></div><div class="dd-links">{links}</div></div></div>')

    def item(label, panel):
        return (f'<li class="has-dd"><button class="menu-btn" aria-expanded="false" aria-haspopup="true"><span>{esc(t(label))}</span>'
                f'<i class="chev" aria-hidden="true"></i></button>{panel}</li>')

    svc_panel = (f'<div class="dd dd-mega"><div class="dd-in">{"".join(svc_cols)}'
                 f'<div class="dd-foot"><a class="link" href="{pg.link("services/index.html")}">{esc(t(UI["all_services"]))}</a></div></div></div>')
    brand = (f'<a class="brand" href="{pg.link("index.html")}" aria-label="Komodo and Ko {esc(t(UI["home"]))}">'
             f'<span class="mark" aria-hidden="true"></span>{WORDMARK}</a>')

    desktop = f"""
<header class="nav"><div class="nav-in">
  <nav aria-label="Main"><ul class="menu">
    {item(UI["nav_services"], svc_panel)}
    {item(UI["nav_packages"], cols_panel(UI["dd_packages"], pkg_links, pg.link("packages/index.html"), UI["all_packages"]))}
    {item(UI["nav_destinations"], cols_panel(UI["dd_destinations"], dest_links, pg.link("destinations/index.html"), UI["all_destinations"]))}
  </ul></nav>
  {brand}
  <div class="nav-right">{lang_switch(pg)}<a class="btn btn-line" href="{pg.link("enquiry.html")}">{esc(t(UI["nav_enquiry"]))}</a>
    <button class="burger" aria-label="{esc(t(UI["menu"]))}" aria-expanded="false"><i></i></button></div>
</div></header>"""

    m_svc = "".join(
        f'<h5><a href="{pg.link(service_own_page(s))}">{esc(t(s["name"]))}</a></h5>'
        + ("" if s.get("steps") else "".join(f'<a class="sub" href="{sub_href(pg, s, a)}">{esc(t(n))}</a>' for a, n, _ in s["items"]))
        for s in SERVICES)
    drawer = f"""
<div class="drawer" role="dialog" aria-modal="true" aria-label="{esc(t(UI["menu"]))}">
  <div class="drawer-top"><a class="brand" href="{pg.link("index.html")}"><span class="mark" aria-hidden="true"></span>{WORDMARK}</a>
    <button class="drawer-close" aria-label="{esc(t(UI["close"]))}">&times;</button></div>
  <div class="drawer-body">
    <details><summary>{esc(t(UI["nav_services"]))}<i class="chev" aria-hidden="true"></i></summary><div class="grp">{m_svc}</div></details>
    <details><summary>{esc(t(UI["nav_packages"]))}<i class="chev" aria-hidden="true"></i></summary><div class="grp">{pkg_links}</div></details>
    <details><summary>{esc(t(UI["nav_destinations"]))}<i class="chev" aria-hidden="true"></i></summary><div class="grp">{dest_links}</div></details>
    <a class="btn btn-ivory" href="{pg.link("enquiry.html")}">{esc(t(UI["nav_enquiry"]))}</a>
    {lang_switch(pg)}
  </div>
</div>"""
    return desktop + drawer


def footer(pg):
    t = pg.t
    socials = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{n}</a></li>' for n, u in CONTACT["social"])
    return f"""
<footer class="footer"><div class="wrap">
  <div class="f-crest"><span class="mark" aria-hidden="true"></span>{WORDMARK}<p>{esc(t(UI["footer_tagline"]))}</p></div>
  <div class="f-grid">
    <div><h3>{esc(t(UI["footer_enquiry"]))}</h3><ul class="f-list">
      <li><a href="mailto:{CONTACT["email_enquiry"]}">{CONTACT["email_enquiry"]}</a></li>
      <li><small>WhatsApp</small><a href="https://wa.me/{CONTACT["whatsapp_intl"]}" target="_blank" rel="noopener">{CONTACT["whatsapp_display"]}</a></li>
      <li><small>{esc(t(UI["footer_company"]))}</small><span>{esc(CONTACT["company"])}</span></li>
      <li><small>{esc(t(UI["footer_office"]))}</small><span>{esc(CONTACT["address"])}</span></li></ul></div>
    <div><h3>{esc(t(UI["footer_partner"]))}</h3><ul class="f-list">
      <li><a href="mailto:{CONTACT["email_partner"]}">{CONTACT["email_partner"]}</a></li></ul></div>
    <div><h3>{esc(t(UI["footer_follow"]))} @komodoandko</h3><ul class="f-list">{socials}</ul></div>
    <div><h3>{esc(t(UI["footer_explore"]))}</h3><ul class="f-list">
      <li><a href="{pg.link("services/index.html")}">{esc(t(UI["nav_services"]))}</a></li>
      <li><a href="{pg.link("packages/index.html")}">{esc(t(UI["nav_packages"]))}</a></li>
      <li><a href="{pg.link("destinations/index.html")}">{esc(t(UI["nav_destinations"]))}</a></li>
      <li><a href="{pg.link("about.html")}">{esc(t(UI["about"]))}</a></li></ul></div>
  </div>
  <div class="f-bottom"><span>&copy; 2026 Komodo and Ko {esc(t(UI["rights"]))}</span>
    <nav aria-label="Legal"><a href="{pg.link("privacy.html")}">{esc(t(UI["privacy"]))}</a></nav></div>
</div></footer>"""


def ver(rel):
    """Short content hash so browsers load the new file after every change."""
    import hashlib
    return hashlib.md5((ROOT / "assets" / rel).read_bytes()).hexdigest()[:8]


def org_jsonld():
    """Organization structured data (name + logo + social profiles) so Google can show
    the brand logo in search results and knowledge panels. Lives on the main homepage only."""
    data = {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": "Komodo and Ko",
        "url": SITE_URL + "/",
        "logo": SITE_URL + "/assets/icons/favicon-512.png",
        "email": CONTACT["email_enquiry"],
        "sameAs": [u for _, u in CONTACT["social"]],
    }
    return f'<script type="application/ld+json">{json.dumps(data)}</script>'


def layout(pg, title, desc, body, home_page=False, scripts=()):
    js = "".join(f'<script src="{pg.asset(s)}?v={ver(s)}" defer></script>' for s in ("js/main.js",) + tuple(scripts))
    return f"""<!doctype html>
<html lang="{pg.lang}"{' class="snap-home"' if home_page else ""}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#283926">
<link rel="alternate" hreflang="en" href="{pg.up_site + clean_url(pg.path) or "."}">
<link rel="alternate" hreflang="id" href="{pg.up_site + 'id/' + clean_url(pg.path) or "."}">
<link rel="alternate" hreflang="x-default" href="{pg.up_site + clean_url(pg.path) or "."}">
<link rel="canonical" href="{pg.link(pg.path)}">
<link rel="icon" href="{pg.asset("icons/favicon-32.png")}?v={ver("icons/favicon-32.png")}" sizes="32x32" type="image/png">
<link rel="icon" href="{pg.asset("icons/favicon-16.png")}?v={ver("icons/favicon-16.png")}" sizes="16x16" type="image/png">
<link rel="icon" href="{pg.asset("icons/favicon-192.png")}?v={ver("icons/favicon-192.png")}" sizes="192x192" type="image/png">
<link rel="apple-touch-icon" href="{pg.asset("icons/apple-touch-icon.png")}?v={ver("icons/apple-touch-icon.png")}">{(chr(10) + org_jsonld()) if home_page and pg.lang == "en" else ""}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="{pg.asset("css/style.css")}?v={ver("css/style.css")}">
</head>
<body class="{'home' if home_page else 'inner'}">
<a class="skip" href="#main">Skip to content</a>
{nav(pg)}
<main id="main">
{body}
</main>
{footer(pg)}
{js}
</body>
</html>
"""


def page_hero(pg, title, lead=None, crumbs=(), style=None):
    t = pg.t
    cr = [f'<a href="{pg.link("index.html")}">{esc(t(UI["home"]))}</a>']
    for label, href in crumbs:
        cr.append('<span aria-hidden="true">/</span>')
        cr.append(f'<a href="{href}">{esc(label)}</a>' if href else f'<span aria-current="page">{esc(label)}</span>')
    bg = f'<div class="bg" style="{style}"></div>' if style else ""
    cls = "page-hero" + ("" if style else " plain")
    ld = f'<p class="lead">{esc(lead)}</p>' if lead else ""
    return (f'<section class="{cls}">{bg}<div><h1>{esc(title)}</h1>{ld}</div>'
            f'<nav class="crumbs" aria-label="Breadcrumb">{"".join(cr)}</nav></section>')


def ed_card(href, title, style, desc=None, meta=None, link_label=None):
    m = f'<span class="meta">{esc(meta)}</span>' if meta else ""
    d = f"<p>{esc(desc)}</p>" if desc else ""
    lk = f'<span class="link">{esc(link_label)}</span>' if link_label else ""
    return (f'<a class="ed" href="{href}"><div class="pic"><div class="bg" style="{style}"></div></div>'
            f'<div class="txt">{m}<h3>{esc(title)}</h3>{d}{lk}</div></a>')


def cta_band(pg):
    t = pg.t
    return f"""<section class="cta"><div class="bg" style="{pic_style(pg, "pages", "cta", ("padar-island", "50% 60%", "cover"))}"></div>
  <div><h2>{esc(t(UI["cta_title"]))}</h2><p>{esc(t(UI["cta_text"]))}</p>
  <div class="btns"><a class="btn btn-ivory" href="{pg.link("enquiry.html")}">{esc(t(UI["plan_now"]))}</a>
  <a class="btn btn-line light" href="https://wa.me/{CONTACT["whatsapp_intl"]}" target="_blank" rel="noopener">{WA_ICON}{esc(t(UI["chat_wa"]))}</a></div></div>
</section>"""


# ---------------------------------------------------------------------------
# Reusable blocks
# ---------------------------------------------------------------------------
def services_grid(pg):
    t = pg.t
    return '<div class="grid g3">' + "".join(
        ed_card(pg.link(service_own_page(s)), t(s["name"]), pic_style(pg, "services", s["slug"], s["pic"]),
                t(s["short"]), link_label=t(UI["discover"]))
        for s in SERVICES) + "</div>"


def services_index_block(pg):
    t = pg.t
    return "".join(
        f'<a class="svc-card" href="{pg.link(service_own_page(s))}">'
        f'<div class="bg" style="{pic_style(pg, "services", s["slug"], s["pic"])}"></div>'
        f'<h3>{esc(t(s["name"]))}</h3><p>{esc(t(s["short"]))}</p>'
        f'<span class="svc-cta">{esc(t(UI["discover"]))}<i>{ARROW_UR}</i></span></a>'
        for s in SERVICES)


def package_card(pg, p, dropdown=False):
    """A package card: a photo with a brass duration tag overlapping its top edge,
    and a footer that is either a round "go" button, or (for categories with
    several durations, like Komodo Tour and Raja Ampat Tour) a duration picker
    that jumps straight to that variant's page."""
    t = pg.t
    cat_href = pg.link(package_own_page(p))
    style = pic_style(pg, "packages", p["slug"], p["pic"])
    if dropdown and p.get("variants"):
        opts = "".join(f'<option value="{variant_href(pg, p, v)}">{esc(t(v["name"]))}</option>' for v in p["variants"])
        footer = (f'<select class="pk-select" data-nav aria-label="{esc(t(p["name"]))}">'
                  f'<option value="{cat_href}" selected>{esc(t(UI["choose_duration"]))}</option>{opts}</select>')
    else:
        footer = f'<a class="pk-go" href="{cat_href}" aria-label="{esc(t(UI["view_package"]))}">{ARROW_UR}</a>'
    return (f'<div class="pk-card"><a class="pk-pic" href="{cat_href}">'
            f'<div class="pk-img"><div class="bg" style="{style}"></div></div>'
            f'<span class="pk-tag">{esc(t(p["duration"]))}</span></a>'
            f'<div class="pk-body"><h3>{esc(t(p["name"]))}</h3>{footer}</div></div>')


def package_grid(pg, cls="g3", exclude=None, dropdown=False):
    t = pg.t
    items = [p for p in PACKAGES if p["slug"] != exclude]
    return f'<div class="grid {cls}">' + "".join(package_card(pg, p, dropdown=dropdown) for p in items) + "</div>"


def dest_card(pg, d, desc=True):
    t = pg.t
    return ed_card(pg.link(f"destinations/{d['slug']}.html"), t(d["name"]), pic_style(pg, "destinations", d["slug"], d["pic"]),
                   t(d["short"]) if desc else None)


def region_card(pg, r):
    """A region card: a photo, then a panel with a large faint numeral echoing the
    place count behind the title, for a bit of editorial flair."""
    t = pg.t
    n = len([d for d in DESTINATIONS if d["region"] == r["slug"]])
    href = pg.link("destinations/index.html") + "#" + r["slug"]
    style = pic_style(pg, "destinations", "region-" + r["slug"], r["pic"])
    return (f'<div class="rg-card"><a class="rg-pic" href="{href}">'
            f'<div class="rg-img"><div class="bg" style="{style}"></div></div></a>'
            f'<div class="rg-body"><span class="rg-num" aria-hidden="true">{n}</span>'
            f'<span class="rg-meta">{esc(t(UI["places_count"]).format(n=n))}</span>'
            f'<h3>{esc(t(r["name"]))}</h3><p>{esc(t(r["short"]))}</p>'
            f'<a class="rg-link" href="{href}">{esc(t(UI["view_region"]))}<i>{ARROW_UR}</i></a></div></div>')


# ---------------------------------------------------------------------------
# Home
# ---------------------------------------------------------------------------
def home(pg):
    t = pg.t
    H = HOME
    feats = "".join(f'<a href="{pg.link(service_own_page(s))}">{esc(t(s["name"]))}</a>' for s in SERVICES)
    why = "".join(f"<div><h3>{esc(t(a))}</h3><p>{esc(t(b))}</p></div>" for a, b in H["why"])
    rail = "".join(region_card(pg, r) for r in REGIONS)
    pkg_rail = "".join(package_card(pg, p, dropdown=True) for p in PACKAGES if p.get("home"))

    body = f"""
<section id="hero" aria-label="Komodo and Ko">
 <video class="hero-video" autoplay muted loop playsinline poster="{pg.asset("img/hero-poster.jpg")}?v={ver("img/hero-poster.jpg")}"
   data-poster-mobile="{pg.asset("img/hero-poster-mobile.jpg")}?v={ver("img/hero-poster-mobile.jpg")}">
  <source media="(max-width:960px)" src="{pg.asset("video/hero-mobile.mp4")}?v={ver("video/hero-mobile.mp4")}" type="video/mp4">
  <source src="{pg.asset("video/hero.mp4")}?v={ver("video/hero.mp4")}" type="video/mp4">
 </video>
 <script>(function(v){{if(matchMedia("(max-width:960px)").matches)v.poster=v.dataset.posterMobile}})(document.currentScript.previousElementSibling)</script>
 <div class="hero-shade"></div>
 <div class="hero-copy">
  <h1><span class="ln"><span>{esc(t(H["h1a"]))} {esc(t(H["h1b"]))}</span></span></h1>
  <p class="tagline tagline-spaced">{esc(t(H["tagline"]))}</p>
  <div class="btns"><a class="btn btn-ivory" href="{pg.link("enquiry.html")}">{esc(t(UI["plan_now"]))}</a></div>
 </div>
</section>

<div class="panel">
 <section class="sec" id="services">
  <div class="wrap"><div class="sec-head"><div><h2>{esc(t(H["services_title"]))}</h2><p>{esc(t(H["services_p"]))}</p></div>
   <div class="rail-ctl"><button type="button" data-rail="-1" aria-label="{esc(t(UI["prev"]))}">{CHEV_L}</button><button type="button" data-rail="1" aria-label="{esc(t(UI["next"]))}">{CHEV_R}</button></div></div></div>
  <div class="rail rail-svc" tabindex="0" aria-label="{esc(t(H["services_title"]))}">{services_index_block(pg)}</div>
 </section>

 <section class="sec tight" id="packages">
  <div class="wrap"><div class="sec-head"><h2>{esc(t(H["packages_title"]))}</h2>
   <div class="sec-head-actions"><a class="link" href="{pg.link("packages/index.html")}">{esc(t(UI["view_all_packages"]))}</a>
    <div class="rail-ctl"><button type="button" data-rail="-1" aria-label="{esc(t(UI["prev"]))}">{CHEV_L}</button><button type="button" data-rail="1" aria-label="{esc(t(UI["next"]))}">{CHEV_R}</button></div></div></div></div>
  <div class="rail" tabindex="0" aria-label="{esc(t(H["packages_title"]))}">{pkg_rail}</div>
 </section>

 <section class="sec paper" id="destinations">
  <div class="wrap"><div class="sec-head"><h2>{esc(t(H["destinations_title"]))}</h2>
   <div class="rail-ctl"><button type="button" data-rail="-1" aria-label="{esc(t(UI["prev"]))}">{CHEV_L}</button><button type="button" data-rail="1" aria-label="{esc(t(UI["next"]))}">{CHEV_R}</button></div></div></div>
  <div class="rail" tabindex="0" aria-label="{esc(t(H["destinations_title"]))}">{rail}</div>
 </section>

 <section class="why"><div class="wrap"><h2>{esc(t(H["why_title"]))}</h2><div class="why-grid">{why}</div></div></section>

 <section class="sec"><div class="wrap"><div class="about">
  <div class="crest" role="img" aria-label="Komodo and Ko"><span class="mark"></span>{WORDMARK}</div>
  <div><h2>{esc(t(H["about_title"]))}</h2><p>{esc(t(H["about_p"]))}</p>
   <a class="btn btn-line" href="{pg.link("about.html")}">{esc(t(UI["learn_more"]))}</a></div>
 </div></div></section>

 {cta_band(pg)}
</div>"""
    return layout(pg, t(H["title"]), t(H["desc"]), body, home_page=True)


# ---------------------------------------------------------------------------
# Services
# ---------------------------------------------------------------------------
def services_index(pg):
    t = pg.t
    title = t(UI["nav_services"])
    body = page_hero(pg, title, t(HOME["services_p"]), [(title, None)], pic_style(pg, "services", "index", ("padar-island", "50% 70%", "cover"))) + \
        f'<section class="sec"><div class="wrap">{services_grid(pg)}</div></section>' + cta_band(pg)
    return layout(pg, f"{title} | Komodo and Ko", t(HOME["services_p"]), body)


def service_page(pg, s):
    t = pg.t
    name = t(s["name"])
    hero = page_hero(pg, name, t(s["short"]), [(t(UI["nav_services"]), pg.link("services/index.html")), (name, None)],
                     pic_style(pg, "services", s["slug"], s["pic"]))
    has_offers = any(f"{s['slug']}/{a}" in OFFERS for a, _, _ in s["items"])
    if s.get("steps"):
        items = "".join(f'<article class="item" id="{a}"><div class="num">{i}</div><h3>{esc(t(n))}</h3><p>{esc(t(d))}</p></article>'
                        for i, (a, n, d) in enumerate(s["items"], 1))
        grid = f'<div class="items">{items}</div>'
    elif has_offers:
        # every offer has its own page: full-bleed photo cards with the title/
        # description over a dark gradient, like the homepage service rail
        cards = "".join(
            f'<a class="svc-card" href="{sub_href(pg, s, a)}"><div class="bg" style="{offer_pic(pg, s, a)}"></div>'
            f'<h3>{esc(t(n))}</h3><p>{esc(t(d))}</p>'
            f'<span class="svc-cta">{esc(t(UI["discover"]))}<i>{ARROW_UR}</i></span></a>'
            for a, n, d in s["items"])
        grid = f'<div class="grid {"g4" if len(s["items"]) == 4 else "g3"} offers">{cards}</div>'
    else:
        def one(a, n, d):
            img = ROOT / "assets" / "img" / "services" / s["slug"] / f"{a}.jpg"
            pic = (f'<div class="item-pic"><div class="bg" style="{pic_style(pg, "services/" + s["slug"], a, s["pic"])}"></div></div>'
                   if img.exists() else "")
            return f'<article class="item{" has-pic" if pic else ""}" id="{a}">{pic}<h3>{esc(t(n))}</h3><p>{esc(t(d))}</p></article>'
        items = "".join(one(a, n, d) for a, n, d in s["items"])
        cls = "items three" if len(s["items"]) in (3, 7) else "items"
        grid = f'<div class="{cls}">{items}</div>'
    intro = (f'<div class="svc-intro"><h2>{esc(name)}</h2><p>{esc(t(s["intro"]))}</p></div>'
              if s["slug"] != "ground-transportation" else "")
    body = hero + f'<div class="wrap">{intro}{grid}</div>' + cta_band(pg)
    return layout(pg, f"{name} | Komodo and Ko", t(s["short"]), body)


FLEET_PIC = ("padar-island", "50% 60%", "cover")


def boat_href(pg, s, a, slug):
    return pg.link(f"services/{s['slug']}/{a}/{slug}.html")


def fleet_card(pg, slug, name, specs, buttons):
    """Full-bleed photo card: name/specs over a bottom gradient, an equal-width CTA
    bar below (buttons: a list of (label, href) tuples, one or two of them)."""
    specs_html = '<span class="sep">|</span>'.join(f"<span>{esc(p)}</span>" for p in specs)
    btns = "".join(f'<a class="fleet-btn" href="{href}">{esc(label)}</a>' for label, href in buttons)
    return (f'<div class="fleet-card"><a class="fleet-media" href="{buttons[0][1]}" style="{pic_style(pg, "fleet", slug, FLEET_PIC)}">'
            f'<div class="fleet-info"><h3>{esc(name)}</h3><p class="fleet-specs">{specs_html}</p></div></a>'
            f'<div class="fleet-actions">{btns}</div></div>')


def offer_fleet_section(pg, s, a):
    """'Our fleet' grid of named vessels for a yacht category or the helicopter page,
    if FLEET/HELICOPTER_FLEET has an entry for this offer's slug."""
    t = pg.t
    key = f"{s['slug']}/{a}"
    boats = FLEET.get(key)
    heli = HELICOPTER_FLEET.get(key)
    if boats:
        cards = "".join(fleet_card(pg, slug, name,
                                    [f'{length} {t(UI["fleet_length"])}', f'{cabins} {t(UI["fleet_cabins"])}', f'{guests} {t(UI["fleet_guests"])}'],
                                    [(t(UI["fleet_learn"]), boat_href(pg, s, a, slug)), (t(UI["fleet_book"]), pg.link("enquiry.html"))])
                         for slug, name, length, cabins, guests in boats)
        n = len(boats)
    elif heli:
        cards = "".join(fleet_card(pg, slug, name, [aircraft, t(UI["fleet_up_to"]).format(n=guests)],
                                    [(t(UI["fleet_learn"]), boat_href(pg, s, a, slug)), (t(UI["fleet_enquire"]), pg.link("enquiry.html"))])
                         for slug, name, aircraft, guests in heli)
        n = len(heli)
    else:
        return ""
    return (f'<section class="sec tight"><div class="wrap">'
            f'<div class="grid {"g4" if n == 4 else "g3"}">{cards}</div></div></section>')


def offer_pic(pg, s, a):
    o = OFFERS.get(f"{s['slug']}/{a}")
    kind, slug = o["img"] if o else ("services", s["slug"])
    return pic_style(pg, kind, slug, s["pic"])


def related_card(pg, path):
    """Card for a 'you may also like' link, given a page path such as packages/honeymoon.html."""
    t = pg.t
    parts = path[:-5].split("/")
    if parts[0] == "packages":
        p = next(x for x in PACKAGES if x["slug"] == parts[1])
        return ed_card(pg.link(package_own_page(p)), t(p["name"]), pic_style(pg, "packages", p["slug"], p["pic"]), meta=t(p["duration"]))
    if parts[0] == "destinations":
        d = next(x for x in DESTINATIONS if x["slug"] == parts[1])
        return dest_card(pg, d)
    s = next(x for x in SERVICES if x["slug"] == parts[1])
    if len(parts) == 3:
        a, n, d = next(x for x in s["items"] if x[0] == parts[2])
        return ed_card(sub_href(pg, s, a), t(n), offer_pic(pg, s, a), t(d))
    return ed_card(pg.link(path), t(s["name"]), pic_style(pg, "services", s["slug"], s["pic"]), t(s["short"]))


def offer_page(pg, s, item):
    t = pg.t
    a, n, d = item
    o = OFFERS[f"{s['slug']}/{a}"]
    name, sname = t(n), t(s["name"])
    hero = page_hero(pg, name, t(o["lead"]),
                     [(t(UI["nav_services"]), pg.link("services/index.html")), (sname, pg.link(service_own_page(s))), (name, None)],
                     offer_pic(pg, s, a))
    if o.get("coming_soon"):
        body = (hero
                + f'<section class="sec"><div class="wrap"><div class="svc-intro">'
                  f'<h2>{esc(t(UI["coming_soon_title"]))}</h2><p>{esc(t(UI["coming_soon_text"]))}</p></div></div></section>'
                + cta_band(pg))
        return layout(pg, f"{name} | {sname} | Komodo and Ko", t(o["lead"]), body)
    see = "".join(related_card(pg, p) for p in o.get("see", []))
    others = [x for x in s["items"] if x[0] != a and f"{s['slug']}/{x[0]}" in OFFERS]
    more = "".join(ed_card(sub_href(pg, s, x[0]), t(x[1]), offer_pic(pg, s, x[0])) for x in others[:4])
    # Fleet pages (yacht categories) lead straight into the "Our fleet" grid: the
    # generic intro paragraphs/points/facts sidebar would just repeat what the
    # fleet cards already show.
    if FLEET.get(f"{s['slug']}/{a}") or HELICOPTER_FLEET.get(f"{s['slug']}/{a}"):
        intro = ""
    else:
        paras = "".join(f'<p class="{"lead" if i == 0 else ""}">{esc(t(x))}</p>' for i, x in enumerate(o["paras"]))
        points = "".join(f"<li>{esc(t(x))}</li>" for x in o["points"])
        side = f"""<aside class="facts"><p class="facts-name">{esc(sname)}</p><p class="facts-text">{esc(t(d))}</p>
      <a class="btn btn-solid" href="{pg.link("enquiry.html")}">{esc(t(UI["plan_now"]))}</a>
      <a class="btn btn-line" href="https://wa.me/{CONTACT["whatsapp_intl"]}" target="_blank" rel="noopener">{WA_ICON}WhatsApp</a></aside>"""
        intro = (f'<div class="wrap"><div class="pkg"><div><div class="block offer-text">{paras}</div>'
                 f'<div class="block"><h2>{esc(t(POINTS_TITLE))}</h2><ul class="ticks">{points}</ul></div></div>{side}</div></div>')
    body = (hero + intro
            + offer_fleet_section(pg, s, a)
            + (f'<section class="sec paper"><div class="wrap"><div class="sec-head"><h2>{esc(t(SEE_TITLE))}</h2></div>'
               f'<div class="grid {"g4" if len(o["see"]) == 4 else "g3"}">{see}</div></div></section>' if see else "")
            + (f'<section class="sec"><div class="wrap"><div class="sec-head"><h2>{esc(sname)}</h2>'
               f'<a class="link" href="{pg.link(service_own_page(s))}">{esc(t(UI["view_all"]))}</a></div>'
               f'<div class="grid g4">{more}</div></div></section>' if more else "")
            + cta_band(pg))
    return layout(pg, f"{name} | {sname} | Komodo and Ko", t(o["lead"]), body)


def boat_detail_sections(pg, slug, name, cat_name, kind="boat"):
    """Fact-sheet content for a boat or helicopter with a BOAT_DETAILS entry, styled
    as one dark charter page: an info bar (class, status, destination, reserve),
    a sticky tab nav (About/Facilities/Cabin or Routes/Gallery/Price/FAQ), an About +
    Facilities + Gallery + Cabin block next to a sticky Charter Price /
    Technical Specification sidebar, then full-width Price and FAQ sections.
    kind="heli" swaps a few labels (Cabins -> Routes, Charter Price -> Flight Price, etc.)
    for the helicopter fact sheet, which reuses this same renderer."""
    t = pg.t
    det = BOAT_DETAILS[slug]
    enquiry = pg.link("enquiry.html")
    wa = f'https://wa.me/{CONTACT["whatsapp_intl"]}'
    is_heli = kind == "heli"
    cabin_label = UI["routes_title"] if is_heli else UI["cabins_title"]

    infobar = (
        f'<div class="boat-infobar"><div class="wrap"><div class="boat-infobar-row">'
        f'<div><span class="label light">{esc(t(UI["heli_class_label"] if is_heli else UI["boat_class_label"]))}</span><p>{esc(cat_name)}</p></div>'
        f'<div><span class="label light">{esc(t(UI["status_label"]))}</span><p>{esc(t(UI["status_available"]))}</p></div>'
        f'<div><span class="label light">{esc(t(UI["destination_label"]))}</span><p>{esc(t(det["destination"]))}</p>'
        f'<span class="boat-depart">{esc(t(det["depart"]))}</span></div>'
        f'<a class="btn btn-ivory boat-reserve" href="{enquiry}">{esc(t(UI["reserve_now"]).format(name=name))}</a>'
        f'</div></div></div>')

    tabs = ("#about", UI["about_title"]), ("#facilities", UI["facilities_title_short"]), \
           ("#cabin", cabin_label), ("#gallery", UI["gallery_title"]), \
           ("#details", UI["details_title"]), ("#faq", UI["faq_title"])
    tabnav = ('<nav class="boat-tabs"><div class="wrap"><div class="boat-tabs-row">'
              + "".join(f'<a href="{href}">{esc(t(label))}</a>' for href, label in tabs)
              + '</div></div></nav>')

    def cabin_media(c):
        photos = c.get("photos") or [c.get("photo")]
        slides = "".join(
            f'<div class="cabin-slide{" on" if i == 0 else ""}" style="{pic_style(pg, f"fleet/{slug}", p, FLEET_PIC)}"></div>'
            for i, p in enumerate(photos))
        if len(photos) <= 1:
            return f'<div class="cabin-media">{slides}</div>'
        dots = "".join(f'<button class="cabin-dot{" on" if i == 0 else ""}" aria-label="{i + 1}"></button>' for i in range(len(photos)))
        return (f'<div class="cabin-media cabin-slider">{slides}'
                f'<button class="cabin-arrow prev" aria-label="Previous photo">{CHEV_L}</button>'
                f'<button class="cabin-arrow next" aria-label="Next photo">{CHEV_R}</button>'
                f'<div class="cabin-dots">{dots}</div></div>')

    def cabin_badge(c):
        return esc(t(c["badge"])) if "badge" in c else f'{c["count"]} {esc(t(UI["cabins_title"]))}'

    cabins_html = "".join(
        f'<div class="cabin-row">{cabin_media(c)}'
        f'<div><h3>{esc(t(c["name"]))}</h3><span class="cabin-count">{cabin_badge(c)}</span>'
        f'<ul class="cabin-feat">{"".join(f"<li>{esc(t(x))}</li>" for x in c["features"])}</ul></div></div>'
        for c in det["cabins"])

    FAC_PREVIEW = 6
    fac_groups_html = "".join(
        f'<div class="fac-group"><h3>{esc(t(cat))}</h3><ul class="fac-items">'
        + "".join(f'<li class="fac-item{"" if i < FAC_PREVIEW else " more"}">{esc(t(item))}</li>'
                   for i, item in enumerate(items))
        + '</ul></div>'
        for cat, items in det.get("facilities_groups", []))
    fac_more_btn = (f'<button class="btn btn-line fac-more-btn" type="button">{esc(t(UI["view_more_facilities"]))}</button>'
                    if any(len(items) > FAC_PREVIEW for _, items in det.get("facilities_groups", [])) else "")
    fac_groups_section = (f'<div class="fac-groups">{fac_groups_html}</div>{fac_more_btn}'
                          if det.get("facilities_groups") else "")

    GALLERY_PREVIEW = 8
    gallery_html = "".join(
        f'<div class="gallery-item{"" if i < GALLERY_PREVIEW else " more"}" '
        f'style="{pic_style(pg, f"fleet/{slug}", photo, FLEET_PIC)}"></div>'
        for i, photo in enumerate(det["gallery"]))
    gallery_more_btn = (f'<button class="btn btn-line gallery-more-btn" type="button">{esc(t(UI["view_more_photos"]))}</button>'
                        if len(det["gallery"]) > GALLERY_PREVIEW else "")

    specs_html = "".join(f'<div><dt>{esc(t(k))}</dt><dd>{esc(t(v))}</dd></div>' for k, v in det["specs"])
    on_request = det.get("price_unit") == "request"
    lowest = det["seasons"][0] if on_request else min(det["seasons"], key=lambda r: r[2])
    vat_pct = det.get("vat_percent")
    vat_suffix = f' <strong class="vat-note">({esc(t(UI["plus_vat"]).format(pct=vat_pct))})</strong>' if vat_pct else ""
    price_unit = ({"en": "", "id": ""} if on_request
                  else UI["per_package"] if det.get("price_unit") == "package" else UI["per_night"])
    side_price_rows = "".join(
        f'<div><dt>{esc(t(pname))}{" · " + esc(t(when)) if when else ""}</dt>'
        f'<dd>{esc(t(price))}<span>{esc(t(price_unit))}'
        f'{" · " + esc(t(UI["min_nights"]).format(n=nights)) if nights else ""}{vat_suffix}</span></dd></div>'
        for pname, when, price, nights in det["seasons"])
    side_price_rows += "".join(
        f'<div><dt>{esc(t(label))}</dt><dd>{esc(t(value))}</dd></div>'
        for label, value in det.get("charter_notes", []))
    shared_html = ""
    if det.get("shared_cabins"):
        shared_rows = "".join(
            f'<div><dt>{esc(t(name))}</dt><dd>{esc(price)}<span>{esc(t(UI["per_person_night"]))}</span></dd></div>'
            for name, price in det["shared_cabins"])
        shared_html = (f'<p class="label light boat-side-spec">{esc(t(UI["shared_cabin_title"]))}</p>'
                        f'<dl class="boat-side-prices">{shared_rows}</dl>')
    price_note_html = f'<p class="boat-side-note">{esc(t(det["price_note"]))}</p>' if det.get("price_note") else ""
    start_note = "" if on_request else f'<p class="boat-side-note">{esc(t(UI["start_from"]))}</p>'
    side = (
        f'<aside class="boat-side"><p class="label light">{esc(t(UI["flight_price_title"] if is_heli else UI["charter_price_title"]))}</p>'
        f'{start_note}'
        f'<p class="boat-price-big">{esc(t(lowest[2]))}<span>{esc(t(price_unit))}{vat_suffix}</span></p>'
        f'<dl class="boat-side-prices">{side_price_rows}</dl>{shared_html}{price_note_html}'
        f'<a class="btn btn-ivory" href="{enquiry}">{esc(t(UI["plan_now"]))}</a>'
        f'<a class="btn btn-line light" href="{wa}" target="_blank" rel="noopener">{WA_ICON}WhatsApp</a>'
        f'<p class="label light boat-side-spec">{esc(t(UI["technical_spec_title"]))}</p>'
        f'<dl class="boat-specs">{specs_html}</dl></aside>')

    main = (
        f'<section id="about"><h2>{esc(t(UI["about_title"]))} {esc(name)}</h2><p>{esc(t(det["about"]))}</p></section>'
        f'<section id="facilities"><h2>{esc(t(UI["heli_facilities_title"] if is_heli else UI["facilities_title"]))}</h2>'
        f'<p>{esc(t(det["facilities_short"]))}</p>{fac_groups_section}</section>'
        f'<section id="gallery"><h2>{esc(t(UI["gallery_title"]))}</h2><div class="gallery-grid">{gallery_html}</div>{gallery_more_btn}</section>'
        f'<section id="cabin"><h2>{esc(t(cabin_label))}</h2><div class="cabin-list">{cabins_html}</div></section>')
    grid = f'<div class="wrap"><div class="boat-grid"><div class="boat-main">{main}</div>{side}</div></div>'

    def contract_items(items):
        parts = []
        for it in items:
            if isinstance(it, tuple):
                label, subs = it
                subs_html = "".join(f"<li>{esc(t(x))}</li>" for x in subs)
                parts.append(f'<li>{esc(t(label))}<ul>{subs_html}</ul></li>')
            else:
                parts.append(f"<li>{esc(t(it))}</li>")
        return "".join(parts)

    details_section = ""
    has_split = any(det.get(f"{kind}_{key}") for kind in ("inclusions", "exclusions") for key in ("private", "sharing"))
    if det.get("inclusions") or det.get("exclusions") or has_split:
        if has_split:
            toggle_html = (
                f'<div class="contract-toggle" role="tablist">'
                f'<button type="button" class="contract-toggle-btn on" data-contract="private">{esc(t(UI["contract_private_tab"]))}</button>'
                f'<button type="button" class="contract-toggle-btn" data-contract="sharing">{esc(t(UI["contract_sharing_tab"]))}</button>'
                f'</div>')
            panels_html = "".join(
                f'<div class="contract-panel" data-contract-panel="{key}"{"" if key == "private" else " hidden"}>'
                f'<div class="contract-grid">'
                f'<div><h3>{esc(t(UI["inclusions_title"]))}</h3>'
                f'<ol class="contract-list">{contract_items(det.get(f"inclusions_{key}", det.get("inclusions", [])))}</ol></div>'
                f'<div><h3>{esc(t(UI["exclusions_title"]))}</h3>'
                f'<ol class="contract-list">{contract_items(det.get(f"exclusions_{key}", det.get("exclusions", [])))}</ol></div></div></div>'
                for key in ("private", "sharing"))
            contract_html = toggle_html + panels_html
        else:
            contract_html = (
                f'<div class="contract-grid">'
                f'<div><h3>{esc(t(UI["inclusions_title"]))}</h3><ol class="contract-list">{contract_items(det.get("inclusions", []))}</ol></div>'
                f'<div><h3>{esc(t(UI["exclusions_title"]))}</h3><ol class="contract-list">{contract_items(det.get("exclusions", []))}</ol></div>'
                f'</div>')
        details_section = (f'<section id="details" class="boat-full"><div class="wrap">'
                            f'<h2>{esc(t(UI["details_title"]))}</h2>{contract_html}'
                            f'</div></section>')

    FAQ_PREVIEW = 8
    faq_html = "".join(
        f'<details class="boat-faq-item{"" if i < FAQ_PREVIEW else " more"}"><summary>{esc(t(q))}</summary><p>{esc(t(ans))}</p></details>'
        for i, (q, ans) in enumerate(det["faq"]))
    faq_more_btn = (f'<button class="btn btn-line faq-more-btn" type="button">{esc(t(UI["view_more_faq"]))}</button>'
                    if len(det["faq"]) > FAQ_PREVIEW else "")
    faq_section = (f'<section id="faq" class="boat-full"><div class="wrap"><h2>{esc(t(UI["faq_heading"]))}</h2>'
                    f'<div class="boat-faq">{faq_html}</div>{faq_more_btn}</div></section>')

    return (f'<div class="boat-dark">{infobar}{tabnav}{grid}{details_section}{faq_section}</div>')


def boat_page(pg, s, item, boat):
    """One page per named yacht in FLEET, linked from its category's 'Our fleet' grid."""
    t = pg.t
    a, n, d = item
    slug, name, length, cabins, guests = boat
    cat_name, sname = t(n), t(s["name"])
    specs = f'{length} {t(UI["fleet_length"])} · {cabins} {t(UI["fleet_cabins"])} · {guests} {t(UI["fleet_guests"])}'
    hero = page_hero(pg, name, specs,
                     [(t(UI["nav_services"]), pg.link("services/index.html")), (sname, pg.link(service_own_page(s))),
                      (cat_name, sub_href(pg, s, a)), (name, None)],
                     pic_style(pg, "fleet", slug, FLEET_PIC))
    det = BOAT_DETAILS.get(slug)
    if det:
        body = hero + boat_detail_sections(pg, slug, name, cat_name) + cta_band(pg)
        return layout(pg, f"{name} | {cat_name} | {sname} | Komodo and Ko", specs, body)

    o = OFFERS.get(f"{s['slug']}/{a}")
    lead = f'<div class="block offer-text"><p class="lead">{esc(t(o["lead"]))}</p></div>' if o else ""
    side = f"""<aside class="facts"><p class="facts-name">{esc(name)}</p><p class="facts-text">{esc(specs)}</p>
      <a class="btn btn-solid" href="{pg.link("enquiry.html")}">{esc(t(UI["plan_now"]))}</a>
      <a class="btn btn-line" href="https://wa.me/{CONTACT["whatsapp_intl"]}" target="_blank" rel="noopener">{WA_ICON}WhatsApp</a></aside>"""
    others = [b for b in FLEET.get(f"{s['slug']}/{a}", []) if b[0] != slug]
    more = "".join(fleet_card(pg, b[0], b[1],
                              [f'{b[2]} {t(UI["fleet_length"])}', f'{b[3]} {t(UI["fleet_cabins"])}', f'{b[4]} {t(UI["fleet_guests"])}'],
                              [(t(UI["fleet_learn"]), boat_href(pg, s, a, b[0])), (t(UI["fleet_book"]), pg.link("enquiry.html"))])
                   for b in others[:4])
    body = (hero + f'<div class="wrap"><div class="pkg"><div>{lead}</div>{side}</div></div>'
            + (f'<section class="sec paper"><div class="wrap"><div class="sec-head"><h2>{esc(cat_name)}</h2>'
               f'<a class="link" href="{sub_href(pg, s, a)}">{esc(t(UI["view_all"]))}</a></div>'
               f'<div class="grid g4">{more}</div></div></section>' if more else "")
            + cta_band(pg))
    return layout(pg, f"{name} | {cat_name} | {sname} | Komodo and Ko", specs, body)


def heli_page(pg, s, item, heli):
    """One page per named aircraft in HELICOPTER_FLEET, linked from its category's
    'Our fleet' grid — the helicopter counterpart of boat_page."""
    t = pg.t
    a, n, d = item
    slug, name, aircraft, guests = heli
    cat_name, sname = t(n), t(s["name"])
    specs = f'{aircraft} · {t(UI["fleet_up_to"]).format(n=guests)}'
    hero = page_hero(pg, name, specs,
                     [(t(UI["nav_services"]), pg.link("services/index.html")), (sname, pg.link(service_own_page(s))),
                      (cat_name, sub_href(pg, s, a)), (name, None)],
                     pic_style(pg, "fleet", slug, FLEET_PIC))
    det = BOAT_DETAILS.get(slug)
    if det:
        body = hero + boat_detail_sections(pg, slug, name, cat_name, kind="heli") + cta_band(pg)
        return layout(pg, f"{name} | {cat_name} | {sname} | Komodo and Ko", specs, body)

    o = OFFERS.get(f"{s['slug']}/{a}")
    lead = f'<div class="block offer-text"><p class="lead">{esc(t(o["lead"]))}</p></div>' if o else ""
    side = f"""<aside class="facts"><p class="facts-name">{esc(name)}</p><p class="facts-text">{esc(specs)}</p>
      <a class="btn btn-solid" href="{pg.link("enquiry.html")}">{esc(t(UI["plan_now"]))}</a>
      <a class="btn btn-line" href="https://wa.me/{CONTACT["whatsapp_intl"]}" target="_blank" rel="noopener">{WA_ICON}WhatsApp</a></aside>"""
    body = hero + f'<div class="wrap"><div class="pkg"><div>{lead}</div>{side}</div></div>' + cta_band(pg)
    return layout(pg, f"{name} | {cat_name} | {sname} | Komodo and Ko", specs, body)


# ---------------------------------------------------------------------------
# Packages
# ---------------------------------------------------------------------------
def packages_index(pg):
    t = pg.t
    title = t(UI["nav_packages"])
    body = page_hero(pg, title, t(UI["dd_packages"]), [(title, None)], pic_style(pg, "packages", "index", ("padar-island", "70% 60%", "cover"))) + \
        f'<section class="sec"><div class="wrap">{package_grid(pg, cls="g3", dropdown=True)}</div></section>' + cta_band(pg)
    return layout(pg, f"{title} | Komodo and Ko", t(UI["dd_packages"]), body)


def package_category_page(pg, p):
    """Landing page for a package that has several durations (Komodo Tour, Raja
    Ampat Tour): an intro plus a card for every duration, and the same dropdown
    shown on the packages grid so guests can jump straight to one."""
    t = pg.t
    name = t(p["name"])
    hero = page_hero(pg, name, t(p["duration"]), [(t(UI["nav_packages"]), pg.link("packages/index.html")), (name, None)],
                     pic_style(pg, "packages", p["slug"], p["pic"]))
    cards = "".join(
        ed_card(variant_href(pg, p, v), t(v["name"]),
                pic_style(pg, "packages", p["slug"] + "-" + v["slug"], v["pic"]),
                meta=t(v["duration"]), link_label=t(UI["view_package"]))
        for v in p["variants"])
    body = (hero + f'<div class="wrap"><div class="svc-intro"><h2>{esc(name)}</h2>'
            f'<p>{esc(t(p["intro"]))}</p></div><div class="grid g3 variants">{cards}</div></div>' + cta_band(pg))
    return layout(pg, f"{name} | Komodo and Ko", t(p["intro"])[:155], body)


def package_variant_page(pg, p, v):
    """One duration of a package category, e.g. Komodo Tour's 5D4N (Private)."""
    t = pg.t
    cat_name, name = t(p["name"]), t(v["name"])
    cat_href = pg.link(package_own_page(p))
    hero = page_hero(pg, f"{cat_name} – {name}", t(v["duration"]),
                     [(t(UI["nav_packages"]), pg.link("packages/index.html")),
                      (cat_name, cat_href), (name, None)],
                     pic_style(pg, "packages", p["slug"] + "-" + v["slug"], v["pic"]))
    others = [x for x in p["variants"] if x["slug"] != v["slug"]]
    other_links = "".join(f'<a class="sub" href="{variant_href(pg, p, x)}">{esc(t(x["name"]))}</a>' for x in others)
    body = package_body(pg, v) + (
        f'<section class="sec paper"><div class="wrap"><div class="sec-head"><h2>{esc(cat_name)}</h2>'
        f'<a class="link" href="{cat_href}">{esc(t(UI["view_all"]))}</a></div>'
        f'<div class="other-durations">{other_links}</div></div></section>' if others else "") + cta_band(pg)
    return layout(pg, f"{name} | {cat_name} | Komodo and Ko", t(v["intro"])[:155], body)


def package_body(pg, p):
    t = pg.t
    blocks = [f'<div class="block"><p class="lead">{esc(t(p["intro"]))}</p></div>']
    if p.get("options"):
        opts = "".join(f"<div><h3>{esc(t(a))}</h3><p>{esc(t(b))}</p></div>" for a, b in p["options"])
        blocks.append(f'<div class="block"><div class="options">{opts}</div></div>')
    if p.get("days"):
        days = "".join(f'<li><b>{esc(t(UI["day"]))} {i}</b><p>{esc(t(d))}</p></li>' for i, d in enumerate(p["days"], 1))
        blocks.append(f'<div class="block"><h2>{esc(t(UI["sample_route"]))}</h2><ol class="days">{days}</ol><p class="note">{esc(t(UI["sample_note"]))}</p></div>')
    if p.get("highlights"):
        hl = "".join(f"<li>{esc(t(x))}</li>" for x in p["highlights"])
        blocks.append(f'<div class="block"><ul class="ticks">{hl}</ul></div>')
    if p.get("includes"):
        inc = "".join(f"<li>{esc(t(x))}</li>" for x in p["includes"])
        blocks.append(f'<div class="block"><h2>{esc(t(UI["typically_includes"]))}</h2><ul class="ticks">{inc}</ul><p class="note">{esc(t(UI["includes_note"]))}</p></div>')
    price = t(p["price"]) if p.get("price") else t(UI["price_on_request"])
    facts = f"""<aside class="facts"><dl>
      <div><dt>{esc(t(UI["duration"]))}</dt><dd>{esc(t(p["duration"]))}</dd></div>
      <div><dt>{esc(t(UI["boat"]))}</dt><dd>{esc(t(p["boat"]))}</dd></div>
      <div><dt>{esc(t(UI["trip_type"]))}</dt><dd>{esc(t(p["type"]))}</dd></div>
      <div><dt>{esc(t(UI["price"]))}</dt><dd class="price">{esc(price)}</dd></div></dl>
      <a class="btn btn-solid" href="{pg.link("enquiry.html")}">{esc(t(UI["plan_now"]))}</a>
      <a class="btn btn-line" href="https://wa.me/{CONTACT["whatsapp_intl"]}" target="_blank" rel="noopener">{WA_ICON}WhatsApp</a></aside>"""
    return f'<div class="wrap"><div class="pkg"><div>{"".join(blocks)}</div>{facts}</div></div>'


def package_page(pg, p):
    """A package with no separate durations (Anniversary, Honeymoon, Corporate
    Event, Yacht Party, Helicopter Tour): one page, like before."""
    t = pg.t
    name = t(p["name"])
    hero = page_hero(pg, name, t(p["duration"]), [(t(UI["nav_packages"]), pg.link("packages/index.html")), (name, None)],
                     pic_style(pg, "packages", p["slug"], p["pic"]))
    others = (f'<section class="sec paper"><div class="wrap"><div class="sec-head"><h2>{esc(t(UI["other_packages"]))}</h2></div>'
              f'{package_grid(pg, cls="g4", exclude=p["slug"])}</div></section>')
    body = hero + package_body(pg, p) + others + cta_band(pg)
    return layout(pg, f"{name} | Komodo and Ko", t(p["intro"])[:155], body)


# ---------------------------------------------------------------------------
# Destinations
# ---------------------------------------------------------------------------
def destinations_index(pg):
    t = pg.t
    title = t(UI["nav_destinations"])

    def region_block(r):
        items = [d for d in DESTINATIONS if d["region"] == r["slug"]]
        cards = "".join(dest_card(pg, d) for d in items)
        style = pic_style(pg, "destinations", "region-" + r["slug"], r["pic"])
        count = t(UI["places_count"]).format(n=len(items))
        return (f'<details class="region" id="{r["slug"]}"><summary><div class="bg" style="{style}"></div>'
                f'<div class="region-txt"><span class="meta">{esc(count)}</span><h3>{esc(t(r["name"]))}</h3>'
                f'<p>{esc(t(r["short"]))}</p></div><i class="chev" aria-hidden="true"></i></summary>'
                f'<div class="grid g3 region-grid">{cards}</div></details>')

    regions = "".join(region_block(r) for r in REGIONS)
    body = page_hero(pg, title, t(UI["dd_destinations"]), [(title, None)], pic_style(pg, "destinations", "index", ("padar-island", "50% 50%", "cover"))) + \
        f'<section class="sec"><div class="wrap"><div class="regions">{regions}</div></div></section>' + cta_band(pg)
    return layout(pg, f"{title} | Komodo and Ko", t(UI["dd_destinations"]), body)


def destination_page(pg, d):
    t = pg.t
    name = t(d["name"])
    hero = page_hero(pg, name, t(d["short"]), [(t(UI["nav_destinations"]), pg.link("destinations/index.html")), (name, None)],
                     pic_style(pg, "destinations", d["slug"], d["pic"]))
    toc, secs = [], []
    for key, head in DEST_HEADINGS:
        h = t(head).format(name=name)
        toc.append(f'<a href="#{key}">{esc(h)}</a>')
        if key == "todo":
            inner = '<ul class="ticks">' + "".join(f"<li>{esc(t(x))}</li>" for x in d["todo"]) + "</ul>"
        else:
            inner = f"<p>{esc(t(d[key]))}</p>"
        secs.append(f'<section id="{key}"><h2>{esc(h)}</h2>{inner}</section>')
    article = (f'<div class="wrap"><div class="article"><nav class="toc" aria-label="{esc(t(UI["on_this_page"]))}">'
               f'<span class="label">{esc(t(UI["on_this_page"]))}</span>{"".join(toc)}</nav>'
               f'<div class="prose">{"".join(secs)}</div></div></div>')
    same_region = [x for x in DESTINATIONS if x["region"] == d["region"]]
    related = [x for x in same_region if x["slug"] != d["slug"]]
    idx = same_region.index(d)
    pick = [related[(idx + i) % len(related)] for i in range(min(4, len(related)))]
    more = (f'<section class="sec paper"><div class="wrap"><div class="sec-head"><h2>{esc(t(UI["more_destinations"]))}</h2>'
            f'<a class="link" href="{pg.link("destinations/index.html")}">{esc(t(UI["all_destinations"]))}</a></div>'
            '<div class="grid g4">' + "".join(dest_card(pg, x) for x in pick) + "</div></div></section>")
    body = hero + article + more + cta_band(pg)
    return layout(pg, f"{name} | Komodo and Ko", t(d["what"])[:155], body)


# ---------------------------------------------------------------------------
# Enquiry, About, Legal
# ---------------------------------------------------------------------------
def enquiry_page(pg):
    t = pg.t
    E = ENQUIRY
    title = t(E["title"])
    F = E["fields"]

    def fld(name, typ="text", full=False, area=False, extra="", optional=False):
        lab, ph = F[name]
        cls = "field full" if full else "field"
        req = "" if optional else " required"
        star = "" if optional else '<span class="req" aria-hidden="true">*</span>'
        ctl = (f'<textarea id="f-{name}" name="{name}" placeholder="{esc(t(ph))}"{req} aria-describedby="e-{name}"></textarea>' if area
               else f'<input id="f-{name}" name="{name}" type="{typ}" placeholder="{esc(t(ph))}"{req} aria-describedby="e-{name}" {extra}>')
        return (f'<div class="{cls}"><label for="f-{name}">{esc(t(lab))}{star}</label>{ctl}'
                f'<span class="err" id="e-{name}" role="alert"></span></div>')
    cfg = {
        "wa": CONTACT["whatsapp_intl"], "email": CONTACT["email_enquiry"],
        "endpoint": CONTACT.get("enquiry_endpoint", ""), "lang": pg.lang,
        "intro": t(E["msg_intro"]), "subject": t(E["msg_subject"]),
        "labels": {k: t(v[0]) for k, v in F.items()},
        "err": {k: t(v) for k, v in E["errors"].items()},
    }
    # Budget: a dropdown of ranges, plus a "write your own" option that reveals a text
    # input — both feed the hidden #f-budget field that actually gets sent.
    budget_opts = "".join(f'<option value="{esc(t(o))}">{esc(t(o))}</option>' for o in E["budget_options"])
    budget_field = (
        f'<div class="field full"><label for="f-budget-select">{esc(t(F["budget"][0]))}<span class="req" aria-hidden="true">*</span></label>'
        f'<div class="budget-pick"><select id="f-budget-select">'
        f'<option value="" disabled selected>{esc(t(E["budget_placeholder"]))}</option>{budget_opts}'
        f'<option value="other">{esc(t(E["budget_other"]))}</option></select>'
        f'<input id="f-budget-other" class="other-input" type="text" placeholder="{esc(t(E["budget_other_ph"]))}" hidden></div>'
        f'<input type="hidden" id="f-budget" name="budget" required aria-describedby="e-budget">'
        f'<span class="err" id="e-budget" role="alert"></span></div>'
    )
    # Service: a checklist so guests can pick several, plus an "Other" box with its own
    # text field under the options — both feed the hidden #f-service field that actually gets sent.
    svc_checks = "".join(f'<label class="chk"><input type="checkbox" value="{esc(t(o))}">{esc(t(o))}</label>' for o in E["service_options"])
    service_field = (
        f'<div class="field full"><label>{esc(t(F["service"][0]))}<span class="req" aria-hidden="true">*</span></label>'
        f'<div class="check-list">{svc_checks}'
        f'<textarea id="f-service-detail" class="other-input" placeholder="{esc(t(E["service_detail_ph"]))}"></textarea></div>'
        f'<input type="hidden" id="f-service" name="service" required aria-describedby="e-service">'
        f'<span class="err" id="e-service" role="alert"></span></div>'
    )
    # "What happens next" shows the five "How it works" steps
    steps = "".join(f"<li><strong>{esc(t(a))}</strong><span>{esc(t(b))}</span></li>" for a, b in HOME["how_steps"])
    body = page_hero(pg, title, t(E["intro"]), [(title, None)], pic_style(pg, "pages", "enquiry", ("padar-island", "50% 80%", "cover"))) + f"""
<div class="wrap"><div class="enq">
  <aside class="enq-side"><h2>{esc(t(E["next_title"]))}</h2><ol>{steps}</ol>
    <div class="contact">
      <div><small>WhatsApp</small><a href="https://wa.me/{CONTACT["whatsapp_intl"]}" target="_blank" rel="noopener">{CONTACT["whatsapp_display"]}</a></div>
      <div><small>Email</small><a href="mailto:{CONTACT["email_enquiry"]}">{CONTACT["email_enquiry"]}</a></div>
    </div></aside>
  <form class="form" id="enquiry-form" novalidate data-cfg='{esc(json.dumps(cfg, ensure_ascii=False))}'>
    {fld("name", extra='autocomplete="name"')}
    {fld("phone", "tel", extra='autocomplete="tel" inputmode="tel"')}
    {fld("email", "email", extra='autocomplete="email"')}
    {fld("guests", "number", extra='min="1" inputmode="numeric"')}
    {fld("dates", full=True)}
    {service_field}
    {budget_field}
    {fld("special_request", full=True, area=True, optional=True)}
    <div class="hp" aria-hidden="true"><label for="f-website">Leave this field empty</label><input id="f-website" name="website" type="text" tabindex="-1" autocomplete="off"></div>
    <div class="form-actions">
      <button type="button" class="btn btn-solid" data-send="wa">{WA_ICON}{esc(t(E["send_wa"]))}</button>
      <button type="button" class="btn btn-line" data-send="email">{MAIL_ICON}{esc(t(E["send_email"]))}</button>
    </div>
    <p class="form-note">{esc(t(E["send_note"]))}</p>
    <div class="form-ok" role="status">{esc(t(E["sent"]))}</div>
  </form>
</div></div>"""
    return layout(pg, f"{title} | Komodo and Ko", t(E["intro"]), body)


def about_page(pg):
    t = pg.t
    title = t(ABOUT["title"])
    paras = "".join(f"<p>{esc(t(x))}</p>" for x in ABOUT["body"])
    why = "".join(f"<div><h3>{esc(t(a))}</h3><p>{esc(t(b))}</p></div>" for a, b in HOME["why"])
    body = page_hero(pg, title, t(ABOUT["lead"]), [(title, None)], pic_style(pg, "pages", "about", ("komodo-dragon", "50% 40%", "cover"))) + f"""
<div class="wrap"><div class="about-body"><span class="label">Komodo and Ko</span><div class="txt">{paras}</div></div></div>
<section class="why"><div class="wrap"><h2>{esc(t(HOME["why_title"]))}</h2><div class="why-grid">{why}</div></div></section>
{cta_band(pg)}"""
    return layout(pg, f"{title} | Komodo and Ko", t(ABOUT["lead"]), body)


TERMS_TABLE = [
    ("Booking conditions", "Private Trip", "Open / Share Trip", "Full-Day Speedboat"),
    ("Initial deposit", "50%", "50%", "50%"),
    ("Deposit refundable", "No", "No", "No"),
    ("Final payment deadline", "30 days before", "30 days before", "30 days before"),
    ("Booking within 30 days", "Full payment", "Full payment", "Full payment"),
    ("One-year advance booking", "30% + 20% + balance", "Same", "Same"),
    ("Guest cancellation", "Non-refundable", "Non-refundable", "Non-refundable"),
    ("Replacement guest", "Subject to approval", "Subject to approval", "Subject to approval"),
    ("Minimum participants", "Not stipulated", "10 guests", "10 guests for shared operation"),
    ("Child policy", "Full rate from age 3", "Full rate from age 3", "Full rate from age 3"),
]


def legal_blocks(fname):
    """Turn the plain text of a legal document (_build/legal/*.txt) into (kind, content) blocks."""
    raw = (ROOT / "_build" / "legal" / fname).read_text(encoding="utf-8").replace("​", "").replace("\f", "")
    lines = raw.splitlines()
    while lines and lines[0].strip():      # drop the document title; the page has its own
        lines.pop(0)
    out, para, state = [], [], {"items": None, "type": None}
    n = len(lines)

    def flush_para():
        if para:
            out.append(("p", " ".join(para)))
            para.clear()

    def flush_list():
        if state["items"]:
            out.append((state["type"], state["items"]))
        state["items"] = None

    def is_caps_heading(s):
        m = re.match(r"^\d+\.\s+(.+)$", s)
        return bool(m) and m.group(1) == m.group(1).upper() and any(c.isalpha() for c in m.group(1))

    i = 0
    while i < n:
        ln = lines[i]
        s = ln.strip()
        if not s:
            flush_para()
            j = i + 1
            while j < n and not lines[j].strip():
                j += 1
            if state["items"] is not None and j < n:
                nxt = lines[j]
                ind = len(nxt) - len(nxt.lstrip())
                body = nxt.strip()
                if ind >= 7 and not body.startswith("●") and not re.match(r"\d+\.\s", body):
                    state["items"][-1] += " " + body      # wrapped line of the previous list item
                    i = j + 1
                    continue
                if ind == 0:
                    flush_list()
            i += 1
            continue
        ind = len(ln) - len(ln.lstrip())
        if ind >= 3:
            flush_para()
            m = re.match(r"^(\d+)\.\s*(.+)$", s)
            if s.startswith("●") or m:
                kind = "ul" if s.startswith("●") else "ol"
                if state["items"] is None or state["type"] != kind:
                    flush_list()
                    state["items"], state["type"] = [], kind
                state["items"].append(s.lstrip("●").strip() if kind == "ul" else m.group(2))
            elif state["items"] is not None:
                state["items"][-1] += " " + s
            else:
                para.append(s)
            i += 1
            continue
        flush_list()
        m = re.match(r"^(\d+)\.\s+(.+)$", s)
        nxt_blank = i + 1 >= n or not lines[i + 1].strip()
        if re.match(r"^\d+\.\d+\.\s", s):
            flush_para()
            out.append(("h3", s))
        elif is_caps_heading(s):
            flush_para()
            title = s
            while i + 1 < n and lines[i + 1].strip() and lines[i + 1].strip() == lines[i + 1].strip().upper() \
                    and not re.match(r"^\d", lines[i + 1].strip()):
                i += 1
                title += " " + lines[i].strip()
            out.append(("h2", title.title().replace("'S", "'s").replace(" At A ", " at a ")))
            if "BOOKING CONDITIONS AT A GLANCE" in title:
                out.append(("table", TERMS_TABLE))
                while i + 1 < n and not is_caps_heading(lines[i + 1].strip()):
                    i += 1
        elif m and m.group(2).endswith("?"):
            flush_para()
            out.append(("h3", s))
        elif m and len(s) < 70 and nxt_blank:
            flush_para()
            out.append(("h2", s))
        elif len(s) <= 48 and s[-1] not in ".:,;?)]" and ":" not in s and nxt_blank and (not para or para[-1][-1] in ".:"):
            flush_para()
            out.append(("h4", s))
        else:
            para.append(s)
        i += 1
    flush_para()
    flush_list()
    return out


def legal_page(pg, data, fname):
    t = pg.t
    title = t(data["title"])
    toc, secs, cur, k = [], [], [], 0

    def close():
        if cur:
            secs.append(f'<section id="s{k}">{"".join(cur)}</section>')
            cur.clear()

    for kind, c in legal_blocks(fname):
        if kind == "h2":
            close()
            k += 1
            toc.append(f'<a href="#s{k}">{esc(c)}</a>')
            cur.append(f"<h2>{esc(c)}</h2>")
        elif kind in ("h3", "h4", "p"):
            cur.append(f"<{kind}>{esc(c)}</{kind}>")
        elif kind == "ul":
            cur.append('<ul class="ticks">' + "".join(f"<li>{esc(x)}</li>" for x in c) + "</ul>")
        elif kind == "ol":
            cur.append('<ol class="steps">' + "".join(f"<li>{esc(x)}</li>" for x in c) + "</ol>")
        elif kind == "table":
            head = "".join(f"<th>{esc(x)}</th>" for x in c[0])
            rows = "".join("<tr>" + f"<th>{esc(r[0])}</th>" + "".join(f"<td>{esc(x)}</td>" for x in r[1:]) + "</tr>" for r in c[1:])
            cur.append(f'<div class="table-wrap"><table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>')
    close()
    note = f'<p class="legal-note">{esc(t(UI["legal_note"]))}</p>' if pg.lang == "id" else ""
    body = (page_hero(pg, title, None, [(title, None)])
            + f'<div class="wrap"><div class="article legal-doc"><nav class="toc" aria-label="{esc(t(UI["on_this_page"]))}">'
              f'<span class="label">{esc(t(UI["on_this_page"]))}</span>{"".join(toc)}</nav>'
              f'<div class="prose">{note}{"".join(secs)}</div></div></div>')
    return layout(pg, f"{title} | Komodo and Ko", title, body)


# ---------------------------------------------------------------------------
def build():
    count = 0
    all_paths = []
    for lang in LANGS:
        base = ROOT if lang == "en" else ROOT / "id"
        pages = {
            "index.html": home,
            "services/index.html": services_index,
            "packages/index.html": packages_index,
            "destinations/index.html": destinations_index,
            "enquiry.html": enquiry_page,
            "about.html": about_page,
            "privacy.html": lambda pg: legal_page(pg, PRIVACY, "privacy.txt"),
        }
        for s in SERVICES:
            pages[service_own_page(s)] = (lambda s: lambda pg: service_page(pg, s))(s)
            for it in s["items"]:
                if f"{s['slug']}/{it[0]}" in OFFERS:
                    pages[offer_own_page(s, it[0])] = (lambda s, it: lambda pg: offer_page(pg, s, it))(s, it)
                for boat in FLEET.get(f"{s['slug']}/{it[0]}", []):
                    pages[f"services/{s['slug']}/{it[0]}/{boat[0]}.html"] = (
                        lambda s, it, boat: lambda pg: boat_page(pg, s, it, boat))(s, it, boat)
                for heli in HELICOPTER_FLEET.get(f"{s['slug']}/{it[0]}", []):
                    pages[f"services/{s['slug']}/{it[0]}/{heli[0]}.html"] = (
                        lambda s, it, heli: lambda pg: heli_page(pg, s, it, heli))(s, it, heli)
        for p in PACKAGES:
            if p.get("variants"):
                pages[package_own_page(p)] = (lambda p: lambda pg: package_category_page(pg, p))(p)
                for v in p["variants"]:
                    pages[f"packages/{p['slug']}/{v['slug']}.html"] = (lambda p, v: lambda pg: package_variant_page(pg, p, v))(p, v)
            else:
                pages[package_own_page(p)] = (lambda p: lambda pg: package_page(pg, p))(p)
        for d in DESTINATIONS:
            pages[f"destinations/{d['slug']}.html"] = (lambda d: lambda pg: destination_page(pg, d))(d)
        all_paths = list(pages)
        for path, fn in pages.items():
            out = base / path
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(fn(Page(lang, path)), encoding="utf-8")
            count += 1
        # services/, packages/ and destinations/ are entirely generated — remove any
        # page a previous build left behind under a slug that was since renamed or
        # removed, so it can't linger (and can't collide with a same-named folder,
        # e.g. services/foo.html next to services/foo/, once URLs drop the .html)
        written = {base / p for p in pages}
        for sub in ("services", "packages", "destinations"):
            folder = base / sub
            if not folder.exists():
                continue
            for stray in folder.rglob("*.html"):
                if stray not in written:
                    stray.unlink()
            for d in sorted(folder.rglob("*"), key=lambda p: -len(p.parts)):
                if d.is_dir() and not any(d.iterdir()):
                    d.rmdir()
    write_sitemap(all_paths)
    write_robots()
    write_credits()
    print(f"Built {count} pages.")


def write_sitemap(paths):
    """List every page, in both languages, with hreflang alternates between them."""
    def page_url(lang, path):
        prefix = "" if lang == "en" else "id/"
        return f"{SITE_URL}/{prefix}{clean_url(path)}"

    entries = []
    for path in paths:
        en_url, id_url = page_url("en", path), page_url("id", path)
        alts = (f'<xhtml:link rel="alternate" hreflang="en" href="{esc(en_url)}"/>'
                f'<xhtml:link rel="alternate" hreflang="id" href="{esc(id_url)}"/>'
                f'<xhtml:link rel="alternate" hreflang="x-default" href="{esc(en_url)}"/>')
        for loc in (en_url, id_url):
            entries.append(f"<url><loc>{esc(loc)}</loc>{alts}</url>")
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
           'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
           + "\n".join(entries) + "\n</urlset>\n")
    (ROOT / "sitemap.xml").write_text(xml, encoding="utf-8")


def write_robots():
    (ROOT / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n", encoding="utf-8")


def write_credits():
    """Photo credits, generated from _build/photos.tsv (file, Unsplash id, photographer, width)."""
    tsv = ROOT / "_build" / "photos.tsv"
    if not tsv.exists():
        return
    lines = ["# Photo credits", "",
             "All photos are from Unsplash and used under the Unsplash License",
             "(free for commercial use, no permission or credit required): https://unsplash.com/license", "",
             "| File | Photographer | Source |", "|---|---|---|"]
    for row in tsv.read_text(encoding="utf-8").splitlines():
        if not row.strip():
            continue
        key, pid, by = row.split("\t")[:3]
        lines.append(f"| assets/img/{key}.jpg | {by} | https://images.unsplash.com/{pid} |")
    (ROOT / "assets" / "img" / "CREDITS.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build()
