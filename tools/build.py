#!/usr/bin/env python3
"""Regenerates the public pages, Knowledge Hub, sitemap.xml and robots.txt.
Run from the project root:  python3 tools/build.py
Edit SITE below if your address changes (e.g. you add a custom domain)."""
import json, html, os, sys, datetime
sys.path.insert(0, os.path.dirname(__file__))
from articles import ARTICLES, CATEGORIES

SITE = {"base": "https://hinducollegewellimada-code.github.io/Portal/", "name": "B/Hindu College",
        "tagline": "Welimada", "updated": "2026-12-20"}
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = html.escape
CATD = {c["slug"]: c for c in CATEGORIES}

NAV = [("index.html", "Home"), ("knowledge-hub/index.html", "Knowledge Hub"), ("index.html#services", "School Services"),
       ("about.html", "About"), ("contact.html", "Contact")]

def w(path, content):
    full = os.path.join(ROOT, path); os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(content)

def header(p, cur):
    items = ""
    for href, label in NAV:
        c = ' aria-current="page"' if href.split("#")[0] == cur and "#" not in href else ""
        items += f'<li><a href="{p}{href}"{c}>{label}</a></li>'
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap nav">
<a class="brand" href="{p}index.html"><img src="{p}assets/img/logo-192.png" width="44" height="44" alt="B/Hindu College logo"><span><b>B/Hindu College</b><small>Welimada · Portal &amp; Knowledge Hub</small></span></a>
<button class="burger" aria-expanded="false" aria-controls="menu">Menu</button>
<nav aria-label="Main"><ul class="menu" id="menu">{items}</ul></nav></div></header>'''

def footer(p):
    return f'''<footer class="site-footer"><div class="wrap"><div class="f-grid">
<div><h2>B/Hindu College Welimada</h2><p>School portal and free educational Knowledge Hub for students, parents and teachers.</p><p>This website is run for the school community. See the <a href="{p}disclaimer.html">Disclaimer</a> for details.</p></div>
<div><h2>Knowledge Hub</h2><ul>{"".join(f'<li><a href="{p}knowledge-hub/category-{c["slug"]}.html">{e(c["name"])}</a></li>' for c in CATEGORIES[:4])}<li><a href="{p}knowledge-hub/index.html">All articles</a></li></ul></div>
<div><h2>School</h2><ul><li><a href="{p}index.html">Home</a></li><li><a href="{p}index.html#services">School services</a></li><li><a href="{p}about.html">About us</a></li><li><a href="{p}contact.html">Contact us</a></li></ul></div>
<div><h2>Legal</h2><ul><li><a href="{p}privacy-policy.html">Privacy Policy</a></li><li><a href="{p}terms.html">Terms &amp; Conditions</a></li><li><a href="{p}disclaimer.html">Disclaimer</a></li><li><a href="{p}sitemap.html">Sitemap</a></li></ul></div>
</div><div class="f-bottom"><span>© <span id="year">2026</span> B/Hindu College, Welimada. All rights reserved.</span><span>Educational content is for general learning.</span></div></div></footer>'''

def page(path, title, desc, body, cur="", og_type="website", schema=None, head_extra="", image="assets/img/og-image.jpg"):
    depth = path.count("/"); p = "../" * depth
    url = SITE["base"] + ("" if path == "index.html" else path)
    ld = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in (schema or []))
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}"><meta name="theme-color" content="#0b4f9c">
<meta property="og:type" content="{og_type}"><meta property="og:site_name" content="B/Hindu College Portal"><meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE["base"]}{image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{p}assets/img/logo-192.png"><link rel="stylesheet" href="{p}assets/css/site.css">{head_extra}{ld}
<script src="{p}assets/js/adsense-config.js"></script></head>
<body>{header(p, cur)}<main id="main">{body}</main>{footer(p)}
<script src="{p}assets/js/site.js" defer></script><script src="{p}assets/js/ads.js" defer></script></body></html>'''

def crumbs(items, p):
    lis = "".join(f'<li><a href="{p}{h}">{e(t)}</a></li>' if h else f'<li aria-current="page">{e(t)}</li>' for t, h in items)
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{lis}</ol></nav>'

def bc_schema(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": t, "item": SITE["base"] + (h if h != "index.html" else "")} for i, (t, h) in enumerate(items)]}

def head(p, title, sub, trail):
    return f'<div class="page-head"><div class="wrap">{crumbs(trail, p)}<h1>{e(title)}</h1><p>{e(sub)}</p></div></div>'

def ad(slot): return f'<aside class="ad-slot" data-slot="{slot}" aria-label="Advertisement"><span class="lbl">Advertisement</span></aside>'

def card(a, p):
    c = CATD[a["cat"]]
    return f'''<article class="card"><div class="body"><a class="tag" href="{p}knowledge-hub/category-{c["slug"]}.html">{c["icon"]} {e(c["name"])}</a>
<h3><a href="{p}knowledge-hub/{a["slug"]}.html">{e(a["title"])}</a></h3><p>{e(a["summary"])}</p>
<span class="meta">{a["date"]} · {a["read"]} min read</span><a class="more" href="{p}knowledge-hub/{a["slug"]}.html" style="margin-top:10px">Read article →</a></div></article>'''

# ---------------- PART 1: home ----------------
def build_home():
    latest = "".join(card(a, "") for a in ARTICLES[:3])
    cats = "".join(f'<a class="card cat-card" href="knowledge-hub/category-{c["slug"]}.html"><span class="ico" aria-hidden="true">{c["icon"]}</span><h3>{e(c["name"])}</h3><p>{e(c["blurb"])}</p></a>' for c in CATEGORIES)
    svc = [("Hindu Attendance.html", "assets/img/attendance.jpg", "Attendance Management", "Record and review daily class attendance. Staff sign-in required."),
           ("Hindu Schedule.html", "assets/img/schedule.jpg", "School Schedule", "Class timetables and examination marks. Staff sign-in required."),
           ("Hindu TMenagement.html", "assets/img/teachers.jpg", "Teacher Management", "Administration of staff accounts. Administrator only."),
           ("Hindu SManagement.html", "assets/img/students.jpg", "Student Management", "Student information system for authorised school staff.")]
    cards = "".join(f'<article class="card svc"><img class="thumb" src="{i}" width="900" height="506" loading="lazy" alt="{e(t)} preview"><div class="body"><h3>{t}</h3><p>{d}</p><a class="btn" style="margin-top:auto;text-align:center" href="{h.replace(" ", "%20")}">Open {t.split()[0]}</a></div></article>' for h, i, t, d in svc)
    cards += '<article class="card svc"><div class="thumb" style="display:grid;place-items:center;font-size:3rem" aria-hidden="true">✦</div><div class="body"><h3>AI Assistant</h3><p>Ask questions about school information (timetables, exams, general details).</p><a class="btn" style="margin-top:auto;text-align:center" href="Ai%20Assitant/index.html">Open AI Assistant</a></div></article>'
    body = f'''<section class="hero"><div class="wrap"><span class="eyebrow">B/Hindu College · Welimada</span><h1>Learning, school services and knowledge in one place</h1>
<p>The official digital portal of B/Hindu College: secure school services for staff, and a free Knowledge Hub with study guides in Science, ICT, Mathematics, English and more.</p>
<div class="btn-row"><a class="btn light" href="knowledge-hub/index.html">Explore the Knowledge Hub</a><a class="btn ghost" href="#services">School services</a></div></div></section>
<section class="block"><div class="wrap"><div class="sec-head"><div><h2>Knowledge Hub categories</h2><p>Free, original study guides written for school students.</p></div><a href="knowledge-hub/index.html">View all articles →</a></div><div class="grid g4">{cats}</div></div></section>
<section class="block" style="padding-top:0"><div class="wrap"><div class="sec-head"><div><h2>Latest articles</h2><p>Practical explanations you can use for study and revision.</p></div></div><div class="grid g3">{latest}</div></div></section>
<section class="block" id="services" style="background:#fff;border-top:1px solid var(--line)"><div class="wrap"><div class="sec-head"><div><h2>School services</h2><p>Internal tools for B/Hindu College staff. Student and teacher data is private and requires sign-in.</p></div></div>
<div class="grid g3">{cards}</div><p class="notice" style="margin-top:22px">These services are for authorised school staff. No student or teacher records are shown publicly on this website.</p></div></section>
<section class="block"><div class="wrap prose"><h2>About this website</h2><p>B/Hindu College, Welimada uses this portal to manage everyday school administration and to share useful educational material with students and families. Read more <a href="about.html">about us</a> or <a href="contact.html">contact the school</a>.</p></div></section>'''
    sch = [{"@context": "https://schema.org", "@type": "EducationalOrganization", "name": "B/Hindu College", "url": SITE["base"], "logo": SITE["base"] + "assets/img/logo-192.png", "address": {"@type": "PostalAddress", "addressLocality": "Welimada", "addressCountry": "LK"}},
           {"@context": "https://schema.org", "@type": "WebSite", "name": "B/Hindu College Portal", "url": SITE["base"]}]
    w("index.html", page("index.html", "B/Hindu College Portal – School Services & Knowledge Hub | Welimada",
        "Official portal of B/Hindu College, Welimada: school services for staff and a free educational Knowledge Hub with study guides for students.", body, cur="index.html", schema=sch))

if __name__ == "__main__":
    import pages
    build_home(); pages.build_all(globals())
