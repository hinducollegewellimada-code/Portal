"""Part 2-4 page builders. Called from build.py."""
import json, os

PH = lambda s: f'<mark>[{s}]</mark>'  # clearly marked placeholder

def build_all(g):
    page, head, crumbs, bc_schema, card, ad, w, e = (g[k] for k in ("page", "head", "crumbs", "bc_schema", "card", "ad", "w", "e"))
    SITE, CATEGORIES, CATD, ARTICLES = g["SITE"], g["CATEGORIES"], g["CATD"], g["ARTICLES"]
    prose = lambda inner: f'<div class="wrap" style="padding:30px 0 56px"><div class="prose">{inner}</div></div>'
    def simple(path, title, sub, desc, inner, trailname):
        trail = [("Home", "index.html"), (trailname, None)]
        w(path, page(path, f"{title} | B/Hindu College", desc, head("", title, sub, trail) + prose(inner), cur=path, schema=[bc_schema([("Home", "index.html"), (trailname, path)])]))

    # ---------- PART 2: essential pages ----------
    simple("about.html", "About Us", "Who we are and why this website exists.", "About the B/Hindu College Portal and Knowledge Hub: school services for staff and free educational articles for students in Welimada, Sri Lanka.", f'''
<h2>B/Hindu College, Welimada</h2><p>B/Hindu College is a school in Welimada, Sri Lanka. This website is its digital portal. It brings the school's internal tools together in one place and shares free educational material with students, parents and teachers.</p>
<h2>What you will find here</h2><ul><li><strong>Knowledge Hub:</strong> original study guides in Science, ICT, Mathematics, English, General Knowledge, technology tutorials and student learning resources.</li><li><strong>School services:</strong> attendance, timetable, teacher management, student management and an AI assistant. These tools are for authorised school staff and are protected by sign-in.</li></ul>
<h2>Our approach to content</h2><p>Knowledge Hub articles are written to explain ideas clearly and to help students learn, not to attract clicks. We aim to keep them accurate and up to date. If you find a mistake, please tell us through the <a href="contact.html">contact page</a> and we will review it.</p>
<h2>Privacy of school records</h2><p>Student and teacher information is never published on this website. See our <a href="privacy-policy.html">Privacy Policy</a>.</p>
<h2>School details</h2><p>Principal / administration: {PH("TO BE ADDED BY THE SCHOOL")}<br>Year established: {PH("TO BE ADDED BY THE SCHOOL")}<br>Official recognition / registration: {PH("ONLY ADD VERIFIED INFORMATION")}</p>''', "About Us")

    simple("contact.html", "Contact Us", "Get in touch with the school or the website team.", "Contact B/Hindu College, Welimada, about this website, corrections to articles, or general enquiries.", f'''
<p>For questions about this website, corrections to Knowledge Hub articles, or privacy requests, contact the school using the details below.</p>
<h2>Contact details</h2><table><tr><th scope="row">Email</th><td>{PH("SCHOOL EMAIL ADDRESS")}</td></tr><tr><th scope="row">Telephone</th><td>{PH("SCHOOL TELEPHONE NUMBER")}</td></tr><tr><th scope="row">Postal address</th><td>B/Hindu College, Welimada, Sri Lanka<br>{PH("FULL POSTAL ADDRESS")}</td></tr><tr><th scope="row">Office hours</th><td>{PH("OFFICE HOURS")}</td></tr></table>
<p class="notice"><strong>Site owner note:</strong> replace every highlighted placeholder above with real, verified school details before applying for Google AdSense. A contact page with real contact information is important for visitor trust.</p>
<h2>Please do not send</h2><p>Do not send passwords, national ID numbers or other sensitive personal information by email.</p>''', "Contact Us")

    simple("privacy-policy.html", "Privacy Policy", f"Last updated {SITE['updated']}", "How the B/Hindu College Portal handles information, cookies, Firebase services and Google advertising.", f'''
<p>This policy explains what information the B/Hindu College Portal (<code>{SITE["base"]}</code>) collects and how it is used.</p>
<h2>1. Public pages</h2><p>Browsing the home page, Knowledge Hub and information pages does not require an account. We do not ask public visitors for personal details. Article search runs entirely in your browser.</p>
<h2>2. School services (staff only)</h2><p>The attendance, schedule, teacher management and student management tools are used by authorised staff. They store school records in Google Firebase (Firestore and Authentication). These records are not displayed on public pages and access is controlled by sign-in and security rules. Visitors who open these tools may be signed in anonymously by Firebase so that the service can function.</p>
<h2>3. Information we do not publish</h2><p>We do not publish student or teacher personal information, contact numbers, marks, medical information or passwords on public pages.</p>
<h2>4. Cookies and similar technologies</h2><p>The public pages do not set their own tracking cookies. Third-party services may use cookies or similar technologies: Firebase (for sign-in), and, if enabled by the site owner, Google AdSense.</p>
<h2>5. Advertising (Google AdSense)</h2><p>When advertising is enabled, third-party vendors including Google use cookies to serve ads based on a user's previous visits to this and other websites. Google's use of advertising cookies enables it and its partners to serve ads based on visits to this site and/or other sites on the Internet. You can opt out of personalised advertising at <a href="https://adssettings.google.com" rel="noopener">Google Ads Settings</a>. More information: <a href="https://policies.google.com/technologies/ads" rel="noopener">How Google uses information from sites that use its services</a>.</p>
<h2>6. Third-party links</h2><p>Articles may link to other websites. We are not responsible for their content or privacy practices.</p>
<h2>7. Children</h2><p>This website is used by students. We do not knowingly collect personal information from children through the public pages.</p>
<h2>8. Your choices and requests</h2><p>To ask about information held about you, or to report a privacy concern, use the <a href="contact.html">contact page</a>.</p>
<h2>9. Changes</h2><p>We may update this policy and will change the date above when we do.</p>''', "Privacy Policy")

    simple("terms.html", "Terms and Conditions", f"Last updated {SITE['updated']}", "Terms and conditions for using the B/Hindu College Portal and Knowledge Hub.", '''
<h2>1. Acceptance</h2><p>By using this website you agree to these terms. If you do not agree, please do not use it.</p>
<h2>2. Public content</h2><p>Knowledge Hub articles are provided for general education. You may read and share links to them. You may not copy articles in bulk or republish them as your own without permission.</p>
<h2>3. School services</h2><p>School services are restricted to authorised users. You must not try to access accounts or data you are not permitted to use, interfere with the service, or attempt to bypass security. Misuse may be reported to school administration.</p>
<h2>4. Accuracy</h2><p>We try to keep information correct but do not guarantee that it is complete or error-free. See the <a href="disclaimer.html">Disclaimer</a>.</p>
<h2>5. Advertising and external links</h2><p>This website may display third-party advertisements and link to external sites. We do not control or endorse them.</p>
<h2>6. Limitation of liability</h2><p>To the extent permitted by law, the school and website operators are not liable for losses arising from use of this website or reliance on its content.</p>
<h2>7. Changes</h2><p>We may change these terms at any time. Continued use means you accept the updated terms.</p>
<h2>8. Contact</h2><p>Questions about these terms: see the <a href="contact.html">contact page</a>.</p>''', "Terms and Conditions")

    simple("disclaimer.html", "Disclaimer", f"Last updated {SITE['updated']}", "Disclaimer for B/Hindu College Portal: educational content is general information and not professional advice.", '''
<h2>Educational purpose</h2><p>Knowledge Hub articles are general learning resources. They are not a replacement for the national syllabus, textbooks, or your teachers' instructions. Always follow your school's guidance for examinations.</p>
<h2>No professional advice</h2><p>Nothing on this website is medical, legal, financial or professional advice.</p>
<h2>Accuracy</h2><p>Information may become outdated. Please verify important facts with official sources. Report errors via the <a href="contact.html">contact page</a>.</p>
<h2>External links and advertising</h2><p>Links and advertisements lead to third-party websites that we do not control. Appearance of an advertisement is not an endorsement.</p>
<h2>Official status</h2><p>This website is a school portal and learning resource. It does not replace official communication from the school or the Ministry of Education.</p>''', "Disclaimer")

    # sitemap.html (human readable)
    cat_li = "".join(f'<li><a href="knowledge-hub/category-{c["slug"]}.html">{e(c["name"])}</a><ul>' + "".join(f'<li><a href="knowledge-hub/{a["slug"]}.html">{e(a["title"])}</a></li>' for a in ARTICLES if a["cat"] == c["slug"]) + "</ul></li>" for c in CATEGORIES)
    simple("sitemap.html", "Sitemap", "Every public page on this website.", "Sitemap of the B/Hindu College Portal: home, Knowledge Hub categories and articles, and information pages.", f'''
<h2>Main pages</h2><ul><li><a href="index.html">Home</a></li><li><a href="knowledge-hub/index.html">Knowledge Hub</a></li><li><a href="about.html">About Us</a></li><li><a href="contact.html">Contact Us</a></li></ul>
<h2>Knowledge Hub</h2><ul>{cat_li}</ul>
<h2>Legal</h2><ul><li><a href="privacy-policy.html">Privacy Policy</a></li><li><a href="terms.html">Terms and Conditions</a></li><li><a href="disclaimer.html">Disclaimer</a></li></ul>
<h2>School services (staff sign-in)</h2><ul><li><a href="Hindu%20Attendance.html">Attendance</a></li><li><a href="Hindu%20Schedule.html">Schedule</a></li><li><a href="Hindu%20TMenagement.html">Teacher Management</a></li><li><a href="Hindu%20SManagement.html">Student Management</a></li><li><a href="Ai%20Assitant/index.html">AI Assistant</a></li></ul>''', "Sitemap")

    _404 = (page("404.html", "Page not found | B/Hindu College", "The page you requested could not be found.",
        '<div class="wrap" style="padding:60px 0;text-align:center"><h1>Page not found</h1><p>Sorry, we could not find that page.</p><p><a class="btn" href="/Portal/index.html">Go to home page</a> <a class="btn" href="/Portal/knowledge-hub/index.html">Knowledge Hub</a></p></div>',
        head_extra='<meta name="robots" content="noindex">'))
    _404 = _404.replace("<head>", '<head><base href="/Portal/">', 1)
    w("404.html", _404)

    # ---------- PART 3: Knowledge Hub ----------
    P = "../"
    def listing(path, title, sub, desc, active, arts):
        chips = f'<a class="chip" style="text-decoration:none;display:inline-block" href="index.html" aria-pressed="{"true" if active is None else "false"}">All</a>' + "".join(
            f'<a class="chip" style="text-decoration:none;display:inline-block" href="category-{c["slug"]}.html" aria-pressed="{"true" if active == c["slug"] else "false"}">{c["icon"]} {e(c["name"])}</a>' for c in CATEGORIES)
        items = ""
        for i, a in enumerate(arts):
            items += f'<div class="item" data-search="{e((a["title"] + " " + a["summary"] + " " + " ".join(a["tags"])).lower())}">{card(a, P)}</div>'
            if i == 3: items += '<div class="item" style="grid-column:1/-1">' + ad("listing") + '</div>'
        trail = [("Home", "index.html"), ("Knowledge Hub", "knowledge-hub/index.html")] + ([(title, None)] if active else [])
        trail[1] = (trail[1][0], trail[1][1] if active else None)
        body = head(P, title, sub, [(t, h) for t, h in trail]) + f'''<div class="wrap" style="padding-bottom:50px"><div class="controls"><label class="sr" for="q" style="position:absolute;left:-999px">Search articles</label><input id="q" class="search" type="search" placeholder="Search articles…" autocomplete="off"><span class="meta" id="count" aria-live="polite">{len(arts)} articles</span></div>
<nav class="chips" aria-label="Categories" style="margin-bottom:22px">{chips}</nav><div class="grid g3" id="list">{items}</div><p id="none" class="notice" hidden>No articles match your search.</p></div>
<script>(function(){{var q=document.getElementById("q"),it=[].slice.call(document.querySelectorAll("#list .item[data-search]")),c=document.getElementById("count"),n=document.getElementById("none");
q.addEventListener("input",function(){{var t=q.value.trim().toLowerCase(),v=0;it.forEach(function(x){{var m=!t||x.getAttribute("data-search").indexOf(t)>-1;x.hidden=!m;if(m)v++}});c.textContent=v+" article"+(v==1?"":"s");n.hidden=v>0}})}})();</script>'''
        sch = [bc_schema([(t, h or path) for t, h in trail]),
               {"@context": "https://schema.org", "@type": "CollectionPage", "name": title, "url": SITE["base"] + path}]
        w(path, page(path, title + " | B/Hindu College", desc, body, cur="knowledge-hub/index.html", schema=sch))
    listing("knowledge-hub/index.html", "B/Hindu College Knowledge Hub", "Free, original study guides in Science, ICT, Mathematics, English and more.",
            "Browse the B/Hindu College Knowledge Hub: original educational articles in Science, ICT, Mathematics, English, General Knowledge, technology tutorials and student learning resources.", None, ARTICLES)
    for c in CATEGORIES:
        listing(f"knowledge-hub/category-{c['slug']}.html", f"{c['name']} Articles", c["blurb"], f"{c['name']} study articles from the B/Hindu College Knowledge Hub. {c['blurb']}", c["slug"], [a for a in ARTICLES if a["cat"] == c["slug"]])

    AUTH = "B/Hindu College Knowledge Hub Team"
    for a in ARTICLES:
        c = CATD[a["cat"]]; path = f"knowledge-hub/{a['slug']}.html"
        parts = a["body"].split("<h2>"); mid = max(2, len(parts) // 2)
        bodyh = "<h2>".join(parts[:mid]) + ad("article-middle") + ("<h2>" + "<h2>".join(parts[mid:]) if parts[mid:] else "")
        rel = [x for x in ARTICLES if x["slug"] != a["slug"] and x["cat"] == a["cat"]] + [x for x in ARTICLES if x["cat"] != a["cat"]]
        rel = "".join(card(x, P) for x in rel[:3])
        side = "".join(f'<li><a href="category-{x["slug"]}.html">{x["icon"]} {e(x["name"])}</a></li>' for x in CATEGORIES)
        trail = [("Home", "index.html"), ("Knowledge Hub", "knowledge-hub/index.html"), (c["name"], f"knowledge-hub/category-{c['slug']}.html"), (a["title"], None)]
        body = f'''<div class="wrap">{crumbs(trail, P)}<div class="layout"><article class="prose" style="max-width:none"><a class="tag" href="category-{c["slug"]}.html">{c["icon"]} {e(c["name"])}</a>
<h1 style="font-size:clamp(1.7rem,4vw,2.4rem);letter-spacing:-.025em;line-height:1.2;margin:12px 0 4px">{e(a["title"])}</h1>
<div class="article-meta"><span>By {AUTH}</span><span>Published <time datetime="{a["date"]}">{a["date"]}</time></span><span>Updated <time datetime="{a["date"]}">{a["date"]}</time></span><span>{a["read"]} min read</span></div>
<p style="font-size:1.12rem;color:var(--muted)">{e(a["summary"])}</p>{ad("article-top")}{bodyh}{ad("article-bottom")}
<div class="author-box"><div aria-hidden="true" style="font-size:2rem">📚</div><div><strong>{AUTH}</strong><span class="meta">Educational articles for B/Hindu College students. Spotted a mistake? <a href="../contact.html">Let us know</a>.</span></div></div></article>
<aside class="side" aria-label="Sidebar"><div class="box"><h2>Categories</h2><ul>{side}</ul></div>{ad("sidebar")}<div class="box"><h2>Search</h2><p class="meta" style="margin:0"><a href="index.html">Search all articles →</a></p></div></aside></div>
<section aria-labelledby="rel" style="padding-bottom:50px"><h2 id="rel">Related articles</h2><div class="grid g3">{rel}</div></section></div>'''
        sch = [bc_schema([(t, h or path) for t, h in trail]),
               {"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "description": a["summary"], "datePublished": a["date"], "dateModified": a["date"],
                "author": {"@type": "Organization", "name": AUTH}, "publisher": {"@type": "EducationalOrganization", "name": "B/Hindu College", "logo": {"@type": "ImageObject", "url": SITE["base"] + "assets/img/logo-192.png"}},
                "mainEntityOfPage": SITE["base"] + path, "image": SITE["base"] + "assets/img/og-image.jpg", "inLanguage": "en", "articleSection": c["name"], "keywords": ", ".join(a["tags"])}]
        w(path, page(path, a["title"] + " | B/Hindu College Knowledge Hub", a["summary"], body, cur="knowledge-hub/index.html", og_type="article", schema=sch))

    # ---------- PART 4: SEO files ----------
    urls = ["", "about.html", "contact.html", "privacy-policy.html", "terms.html", "disclaimer.html", "sitemap.html", "knowledge-hub/index.html"] + \
           [f"knowledge-hub/category-{c['slug']}.html" for c in CATEGORIES] + [f"knowledge-hub/{a['slug']}.html" for a in ARTICLES]
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f'<url><loc>{SITE["base"]}{u}</loc><lastmod>{SITE["updated"]}</lastmod></url>\n' for u in urls) + "</urlset>\n"
    w("sitemap.xml", xml)
    w("robots.txt", f"User-agent: *\nAllow: /\n\n# Private tools are excluded from search results with noindex meta tags.\n# (They are not blocked here so that crawlers can read that noindex instruction.)\n\nSitemap: {SITE['base']}sitemap.xml\n")
    print("built", len(urls), "public URLs")
