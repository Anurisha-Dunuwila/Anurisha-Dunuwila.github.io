#!/usr/bin/env python3
"""Static site generator for the portfolio (Python 3.8+ standard library only).

The site is one scrolling page, index.html, with a fixed navigation bar on the left.

    python src/build.py            # regenerate index.html from src/content.py
    python src/build.py --serve    # rebuild on every change and serve on http://localhost:8000
"""
import functools
import html
import http.server
import json
import re
import subprocess
import sys
import threading
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import content as c  # noqa: E402
from content import SITE  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
IMG = "assets/img/"


# ------------------------------------------------------------------ helpers
def join(items, sep="\n"):
    return sep.join(i for i in items if i)


def esc(text):
    """Plain text for an attribute: tags dropped, quotes escaped."""
    return html.escape(re.sub(r"<[^>]+>", "", html.unescape(text)), quote=True)


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", html.unescape(text).lower()).strip("-")


def bi(name, cls=""):
    k = f" {cls}" if cls else ""
    return f'<i class="bi bi-{name}{k}" aria-hidden="true"></i>'


def link_icon(url, label):
    """Pick a Bootstrap icon for a link from where it points."""
    u, l = url.lower(), label.lower()
    for key, name in [("github.com", "github"), ("youtu", "youtube"), ("linkedin.com", "linkedin"), ("lnkd.in", "linkedin"),
                      ("scholar.google", "mortarboard"), ("ieeexplore", "journal-text"), ("doi.org", "journal-text"), (".pdf", "file-earmark-pdf"),
                      ("drive.google", "file-earmark-check")]:
        if key in u:
            return "play-btn" if name == "linkedin" and "video" in l else name
    return "box-arrow-up-right"


def ext_link(url, label):
    return f'<a class="tag-link" href="{url}" target="_blank" rel="noopener">{bi(link_icon(url, label))}<span>{label}</span></a>'


def links_row(links):
    inner = join((ext_link(u, l) for u, l in links or []), " ")
    return f'<div class="links">{inner}</div>' if inner else ""


def tags(items, cls="tags"):
    return f'<ul class="{cls}">' + join(f"<li>{t}</li>" for t in items) + "</ul>" if items else ""


def labeled(label, html):
    """A small label and its tags on one line: "TECHNOLOGIES: [a] [b] [c]"."""
    return f'<div class="label-row"><span class="entry-label">{label}:</span>{html}</div>' if html else ""


def bullets(points):
    return '<ul class="bullets">' + join(f"<li>{p}</li>" for p in points) + "</ul>" if points else ""


def zoom(src, alt, group, info="", inner=None, cls="zoom"):
    """A button that opens the image (and its group) in the lightbox. info: extra HTML for the caption."""
    body = inner if inner is not None else f'<img src="{IMG}{src}" alt="{esc(alt)}" loading="lazy">'
    tpl = f"<template>{info}</template>" if info else ""
    return (f'<button class="{cls}" type="button" data-src="{IMG}{src}" data-group="{group}" '
            f'aria-label="Enlarge: {esc(alt)}">{body}{tpl}</button>')


def media(images, group, placeholder_icon=None, cls=""):
    """Fixed-height frame: each image shown whole over a blurred copy of itself; several form a stack."""
    k = f" {cls}" if cls else ""
    if not images:
        if not placeholder_icon:
            return ""
        return f'<div class="media is-placeholder{k}" aria-hidden="true">{bi(placeholder_icon)}</div>'
    n = len(images)
    frames = join(zoom(src, alt, group, f"<p>{alt}</p>", cls="media-frame", inner=(
        f'<span class="media-backdrop" style="background-image:url(\'{IMG}{src}\')"></span>'
        f'<img src="{IMG}{src}" alt="{esc(alt)}" loading="lazy">'))
        .replace('class="media-frame"', f'class="media-frame" style="--i:{i}"')
        for i, (src, alt) in enumerate(images))
    count = f'<span class="media-count">{bi("images")} {n} photos</span>' if n > 1 else ""
    return (f'<div class="media{" is-deck" if n > 1 else ""}{k}" style="--n:{n}">{frames}{count}'
            f'<span class="media-zoom">{bi("arrows-fullscreen")}</span></div>')


# ------------------------------------------------------------------- icons
# Icons Bootstrap Icons lacks, as inline SVG drawn with currentColor.
def _svg_file(name):
    raw = (ROOT / "assets" / "img" / "icons" / f"{name}.svg").read_text(encoding="utf-8")
    box = re.search(r'viewBox="([^"]+)"', raw).group(1)
    inner = re.sub(r"<title>.*?</title>", "", raw[raw.index(">") + 1:raw.rindex("</svg>")])
    return box, inner


SVG = {name: _svg_file(name) for name in ["google-scholar", "researchgate"]}
SVG["orcid"] = ("0 0 24 24", '<circle cx="12" cy="12" r="10.6" fill="none" stroke="currentColor" stroke-width="1.7"/><text x="12" y="16.1" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-size="11" font-weight="700" fill="currentColor">iD</text>')


def icon(name):
    if name.startswith("bi-"):
        return bi(name[3:])
    box, inner = SVG[name]
    return f'<svg class="icon" viewBox="{box}" fill="currentColor" aria-hidden="true" focusable="false">{inner}</svg>'


# ---------------------------------------------------------------- dates
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def date_key(d):
    """'2026-08' -> (2026, 8); '2026' -> (2026, 6) so month-less items sit mid-year."""
    y, _, m = str(d).partition("-")
    return int(y), int(m) if m else 6


def date_label(d):
    y, _, m = str(d).partition("-")
    return f"{MONTHS[int(m) - 1]} {y}" if m else y


# ---------------------------------------------------------- publications
def highlight_me(authors):
    for n in sorted(c.MY_NAMES, key=len, reverse=True):
        authors = re.sub(rf"(?<![\w>.]){re.escape(n)}(?![\w<])", f"<strong>{n}</strong>", authors, count=1)
        if "<strong>" in authors:
            break
    return authors


def guess_kind(venue):
    if re.search(r"arxiv|biorxiv|medrxiv|ssrn|preprint", venue, re.I):
        return "preprint"
    if re.search(r"conference|proceedings|symposium|workshop|congress|meeting|\bconf\b", venue, re.I):
        return "conference"
    return "journal"


def load_publications():
    """Google Scholar list (data/scholar.json) merged with PUBLICATION_DETAILS; newest first."""
    path = ROOT / "data" / "scholar.json"
    scholar = json.loads(path.read_text(encoding="utf-8")) if path.exists() else []
    details = list(c.PUBLICATION_DETAILS)
    used, pubs = set(), []
    for s in scholar:
        d = next((d for d in details if s["title"].lower().startswith(d["match"].lower())), {})
        if d:
            used.add(id(d))
        venue = d.get("venue") or s["venue"]
        kind = d.get("kind") or guess_kind(venue)
        if kind == "preprint" and not d.get("venue"):
            venue = venue.split(",")[0]
        links = [l for l in d.get("links", []) if "scholar.google" not in l[0]]
        if s.get("url"):
            links.append((s["url"], "Google Scholar"))
        pubs.append({
            "kind": kind,
            "title": d.get("title") or s["title"],
            "authors": d.get("authors") or s["authors"],
            "venue": venue, "short": d.get("short", ""), "place": d.get("place", ""),
            "year": s["year"], "on": d.get("on") or str(s["year"] or ""),
            "citations": s.get("citations", 0),
            "links": links,
            "skills": d.get("skills", []),
        })
    for d in details:  # details not (yet) on Scholar, e.g. when data/scholar.json is missing
        if id(d) not in used and d.get("title") and d.get("venue"):
            pubs.append(dict(d, kind=d.get("kind") or guess_kind(d["venue"]), year=int(d["on"][:4]),
                             citations=0, links=list(d.get("links", []))))
    return sorted(pubs, key=lambda p: date_key(p["on"] or "0"), reverse=True)


PUBLICATIONS = load_publications()


# ------------------------------------------------------------------ news
def news_events():
    """Every dated item on the site, as (date, kind, html), newest first."""
    ev = []

    def add(e, kind, auto):
        n = e.get("news")
        if n is False:
            return
        if n:
            ev.extend((d, kind, t) for d, t in n)
        elif auto:
            ev.append((auto[0], kind, auto[1]))

    for e in c.EDUCATION:
        add(e, "Education", (e["start"], f"Started {e['heading']} at {e['alt']}.") if e.get("start") else None)
    for e in c.EXPERIENCE:
        role = re.sub(r"\s*\(.*?\)", "", e["heading"])
        add(e, "Position", (e["start"], f"Joined {e['alt']} as {role}.") if e.get("start") else None)
    for a in c.AWARDS:
        add(a, "Award", (a["on"], a["title"] + ".") if a.get("on") else None)
    verbs = {"preprint": ("Preprint", "New preprint on"), "journal": ("Article", "Article published in"),
             "conference": ("Paper", "Paper published at")}
    for p in PUBLICATIONS:
        label, verb = verbs.get(p["kind"], verbs["conference"])
        ev.append((p["on"], label, f"{verb} {p['short'] or p['venue']}: <em>{p['title']}</em>."))
    ev += [(d, "News", t) for d, t in c.NEWS_EXTRA]
    return sorted(ev, key=lambda x: date_key(x[0]), reverse=True)


# ------------------------------------------------------------ research tags
def check_tags():
    """Warn about tags that are misspelled or that no project carries (their chip would lead nowhere)."""
    known = set(c.RESEARCH_TAGS)
    used = set()
    for item in [*c.RESEARCH, *c.ENGAGEMENTS]:
        for t in item.get("tags", []):
            if t not in known:
                print(f"warning: tag {t!r} on {item['id']!r} is not in RESEARCH_TAGS", file=sys.stderr)
            used.add(t)
    for t in known - used:
        print(f"warning: research tag {t!r} is not used by any project", file=sys.stderr)


def tag_target(tag):
    """Id of the first project carrying the tag."""
    for item in [*c.RESEARCH, *c.ENGAGEMENTS]:
        if tag in item.get("tags", []):
            return item["id"]
    return "research"


def tag_attr(item):
    return " ".join(slug(t) for t in item.get("tags", []))


# ------------------------------------------------------------ expertise labels
EXPERTISE_BY_KEY = {x["key"]: x for x in c.EXPERTISE}
SOFT_KEY = "soft"


def check_skills():
    """Warn about expertise keys or soft skills that do not exist in EXPERTISE."""
    soft = set(EXPERTISE_BY_KEY[SOFT_KEY]["tools"]) if SOFT_KEY in EXPERTISE_BY_KEY else set()
    for item in [*c.EXPERIENCE, *c.RESEARCH, *c.ENGAGEMENTS, *c.PUBLICATION_DETAILS, *c.POSTERS, *c.PORTFOLIO]:
        for k in item.get("skills", []):
            if k not in EXPERTISE_BY_KEY:
                print(f"warning: skill {k!r} is not an EXPERTISE key", file=sys.stderr)
    tools = {t for x in c.EXPERTISE for t in x["tools"]}
    for v in c.VOLUNTEERING:
        for s in v.get("tech", []):
            if s not in tools:
                print(f"warning: technology {s!r} on {v['title']!r} is not in any Expertise card", file=sys.stderr)
        for s in v.get("soft_skills", []):
            if s not in soft:
                print(f"warning: soft skill {s!r} is not listed in the Soft Skills card", file=sys.stderr)


def skill_labels(keys, link=True, label=True):
    """Expertise labels: icon + short name, linking to the matching card in Expertise & Skills."""
    keys = [k for k in keys or [] if k in EXPERTISE_BY_KEY]
    if not keys:
        return ""
    def one(k):
        x = EXPERTISE_BY_KEY[k]
        inner = f'{bi(x["icon"])}<span>{x["label"]}</span>'
        return (f'<li><a href="#skill-{k}" title="{x["title"]}">{inner}</a></li>' if link
                else f'<li><span title="{x["title"]}">{inner}</span></li>')
    html = f'<ul class="skill-labels">{join(one(k) for k in keys)}</ul>'
    return labeled("Expertise", html) if label else html


def skill_icons(keys):
    """Compact icon-only labels for the portfolio thumbnails' hover overlay."""
    keys = [k for k in keys or [] if k in EXPERTISE_BY_KEY]
    icons = join((f'<span class="skill-icon" title="{EXPERTISE_BY_KEY[k]["title"]}">{bi(EXPERTISE_BY_KEY[k]["icon"])}</span>'
                  for k in keys), "")
    return f'<span class="portfolio-skills">{icons}</span>' if icons else ""


def soft_labels(names):
    if not names:
        return ""
    items = join(f'<li><a href="#skill-{SOFT_KEY}">{n}</a></li>' for n in names)
    return labeled("Soft skills", f'<ul class="skill-labels skill-labels--soft">{items}</ul>')


# --------------------------------------------------------------- layout parts
def sidebar():
    new_tab = ' target="_blank" rel="noopener"'
    socials = join(
        f'<a href="{u}"{"" if u.startswith("mailto:") else new_tab} '
        f'aria-label="{l}" title="{l}">{icon(i)}</a>' for i, u, l in c.PROFILE_LINKS)
    nav = join(f'<li><a href="#{sid}">{bi(ic, "navicon")}<span>{label}</span></a></li>' for sid, ic, label in c.NAV)
    return f"""<header id="header" class="sidebar">
  <div class="profile-img"><img src="{IMG}{c.PROFILE["photo"]}" alt="Portrait of {SITE["name"]}" width="120" height="120"></div>
  <a href="#about" class="sitename">{SITE["name"]}</a>
  <div class="social-links">
    {socials}
  </div>
  <nav id="navmenu" class="navmenu" aria-label="Sections">
    <ul>
      {nav}
    </ul>
  </nav>
</header>
<button class="header-toggle" type="button" aria-controls="header" aria-expanded="false" aria-label="Open navigation">{bi("list")}</button>"""


def section(sid, title, subtitle, inner, alt=False):
    """Sections alternate between white and a tinted background, in NAV order."""
    order = [n[0] for n in c.NAV]
    alt = order.index(sid) % 2 == 1 if sid in order else alt
    sub = f"<p>{subtitle}</p>" if subtitle else ""
    return f"""<section id="{sid}" class="section{" light-background" if alt else ""}">
  <div class="container">
    <div class="section-title">
      <h2>{title}</h2>
      {sub}
    </div>
    {inner}
  </div>
</section>"""


def last_updated():
    """Month of the last change to the content (stable between rebuilds)."""
    watched = ["src/content.py", "data/scholar.json"]
    try:
        dirty = subprocess.run(["git", "status", "--porcelain", "--", *watched], cwd=ROOT,
                               capture_output=True, text=True, timeout=10).stdout.strip()
        if dirty:
            t = time.localtime()
            return f"{MONTHS[t.tm_mon - 1]} {t.tm_year}"
        out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", *watched],
                             cwd=ROOT, capture_output=True, text=True, timeout=10).stdout.strip()
        y, m, _ = out.split("-")
        return f"{MONTHS[int(m) - 1]} {y}"
    except Exception:
        return ""


# ------------------------------------------------------------------ sections
def about():
    P, A = c.PROFILE, c.ABOUT
    chips = join(f'<li><a class="chip" href="#{tag_target(t)}" data-tag="{slug(t)}">{t}</a></li>' for t in c.RESEARCH_TAGS)
    half = (len(A["facts"]) + 1) // 2
    facts = [A["facts"][:half], A["facts"][half:]]
    facts = join('<ul class="facts">' + join(f'<li>{bi("chevron-right")}<strong>{k}:</strong> <span>{v}</span></li>'
                                             for k, v in col) + "</ul>" for col in facts)
    inner = f"""<div class="about-grid">
  <div class="about-profile">
    <img class="about-photo" src="{IMG}{P["photo"]}" alt="Portrait of {SITE["name"]}" width="240" height="240">
    <p class="profile-name">{SITE["full_name"]}</p>
    <p class="profile-title">{P["title"]}</p>
    <p class="profile-aff"><a href="{P["affiliation_url"]}" target="_blank" rel="noopener">{P["affiliation"]}</a></p>
    <p class="profile-loc">{bi("geo-alt")} {P["location"]}</p>
  </div>
  <div class="about-content">
    {join(f'<p class="about-bio">{p}</p>' for p in c.BIO)}
    <p class="focus-label">Research focus</p>
    <ul class="chips" aria-label="Research focus: select one to see the related research">{chips}</ul>
    <div class="facts-row">{facts}</div>
  </div>
</div>"""
    return section("about", "About", "", inner)


def news():
    items = join(f'<li><span class="news-date">{date_label(d)}</span><span class="news-text"><span class="news-kind">{k}</span> {t}</span></li>'
                 for d, k, t in news_events()[:c.NEWS_COUNT])
    return section("news", "News", "", f'<ul class="news">{items}</ul>', alt=True)


def org_line(org):
    url, name = org
    inner = f'<a href="{url}" target="_blank" rel="noopener">{name}</a>' if url else name
    return f'<p class="entry-org">{inner}</p>'


def entry(e, default_icon):
    """Education / experience row: logo (or an icon when there is none), then the details."""
    badge = f' <span class="badge badge-{slug(e["type"])}">{e["type"]}</span>' if e.get("type") else ""
    date = f'<p class="entry-date">{e["date"]}{badge}</p>' if e.get("date") or badge else ""
    inline = e.get("text") and e.get("links_inline")  # links sit at the end of the text line instead of below
    after = (" " + join((ext_link(u, l) for u, l in e.get("links") or []), " ")) if inline else ""
    text = f'<p class="entry-text">{e["text"]}{after}</p>' if e.get("text") else ""
    courses = labeled("Relevant coursework", tags(e.get("courses"), "tags tags--soft"))
    tech = labeled("Technologies", tags(e.get("tech")))
    logo = (f'<div class="entry-logo"><img src="{IMG}{e["logo"]}" alt="{e["alt"]}" loading="lazy"></div>' if e.get("logo")
            else f'<div class="entry-logo entry-logo--icon" aria-hidden="true">{bi(e.get("icon", default_icon))}</div>')
    return f"""<article class="entry">
  {logo}
  <div class="entry-body">
    <h3>{e["heading"]}</h3>
    {org_line(e["org"])}
    {date}
    {text}
    {join(f'<p class="entry-part">{part[0]}</p>' + join(f'<p class="entry-text">{x}</p>' for x in part[1:])
          for part in e.get("parts", []))}
    {bullets(e.get("points"))}
    {courses}{tech}{skill_labels(e.get("skills"))}{"" if inline else links_row(e.get("links"))}
  </div>
</article>"""


def education():
    def cert(t, issuer, u):
        text = f"{t} – {issuer}"
        return f'<li><a href="{u}" target="_blank" rel="noopener">{text}</a></li>' if u else f"<li>{text}</li>"
    certs = join(cert(*x) for x in c.CERTIFICATIONS)
    certs = (f'<h3 class="sub-title cert-title" id="certifications">Certifications</h3><ul class="cert-list">{certs}</ul>'
             if certs else "")
    return section("education", "Education", "",
                   f'<div class="entries">{join(entry(e, "mortarboard") for e in c.EDUCATION)}</div>{certs}')


def experience():
    return section("experience", "Professional Experience", "",
                   f'<div class="entries">{join(entry(e, "briefcase") for e in c.EXPERIENCE)}</div>')


def research_card(r):
    star = '<span class="badge badge-individual">Individual project</span>' if r.get("individual") else ""
    tool_tags = labeled("Technologies", tags(r.get("tech")))
    return f"""<article class="rcard" id="{r["id"]}" data-tags="{tag_attr(r)}">
  <div class="rcard-body">
    <h4>{r["title"]}</h4>
    <p class="rcard-meta">{r["date"]} {star}</p>
    {bullets(r["points"])}
    {tool_tags}
    {skill_labels(r.get("skills"))}
    {tags(r.get("tags"), "tags tags--topic")}
  </div>
</article>"""


def engagement_card(e):
    desc = join(f"<p>{p}</p>" for p in e["description"])
    return f"""<article class="rcard" id="{e["id"]}" data-tags="{tag_attr(e)}">
  {media(e["images"], e["id"], cls="rcard-media")}
  <div class="rcard-body">
    <h4>{e["title"]}</h4>
    <p class="rcard-meta">{e["meta"]}</p>
    {desc}
    {skill_labels(e.get("skills"))}
    {tags(e.get("tags"), "tags tags--topic")}
  </div>
</article>"""


def research():
    lab, place = c.RESEARCH_LAB
    inner = f"""<div class="lab-head">
  <h3>{lab}</h3><p>{place}</p>
</div>
<div class="rgrid">
{join(research_card(r) for r in c.RESEARCH)}
</div>
<h3 class="sub-title" id="engagements">Research Engagements</h3>
<p class="sub-lede">Conference presentations and poster competitions</p>
<div class="rgrid">
{join(engagement_card(e) for e in c.ENGAGEMENTS)}
</div>"""
    return section("research", "Research Experience", "", inner, alt=True)


def pub_links(links):
    """Plain inline links after a paper's title, e.g. [IEEE Xplore] [Google Scholar]."""
    inner = join((f'<a href="{u}" target="_blank" rel="noopener">{bi(link_icon(u, l))}{l}</a>' for u, l in links or []), " ")
    return f' <span class="pub-links">{inner}</span>' if inner else ""


def pub_entry(p, n=None):
    num = f'<span class="pub-num">[{n}]</span>' if n else ""
    where = ", ".join(x for x in [f'<em>{p["venue"]}</em>', p.get("place"), str(p["year"] or "")] if x)
    cites = f' · cited by {p["citations"]}' if p.get("citations") else ""
    return f"""<li class="pub">
  {num}<div>
    <p class="pub-title">{p["title"]}{pub_links(p["links"])}</p>
    <p class="pub-authors">{highlight_me(p["authors"])}</p>
    <p class="pub-venue">{where}.{cites}</p>
    {skill_labels(p.get("skills"), label=False)}
  </div>
</li>"""


def poster_entry(p):
    note = f' {p["note"]}' if p.get("note") else ""
    return f"""<li class="pub">
  <div>
    <p class="pub-title">{p["title"]}</p>
    <p class="pub-authors">{highlight_me(p["authors"])}</p>
    <p class="pub-venue">Poster: <em>{p["where"]}</em>.{note}</p>
    {skill_labels(p.get("skills"), label=False)}
  </div>
</li>"""


def publications():
    def numbered(pubs):
        return '<ol class="pubs">' + join(pub_entry(p, len(pubs) - i) for i, p in enumerate(pubs)) + "</ol>"
    by = {k: [p for p in PUBLICATIONS if p["kind"] == k] for k in ("journal", "conference", "preprint")}
    groups = [
        ("Journal articles", numbered(by["journal"]) if by["journal"] else ""),
        ("Conference papers", numbered(by["conference"]) if by["conference"] else ""),
        ("Preprints", '<ul class="pubs">' + join(pub_entry(p) for p in by["preprint"]) + "</ul>" if by["preprint"] else ""),
        ("Posters", '<ul class="pubs">' + join(poster_entry(p) for p in c.POSTERS) + "</ul>" if c.POSTERS else ""),
    ]
    inner = join(f'<div class="pub-group"><h3 class="sub-title">{t}</h3>{body}</div>' for t, body in groups if body)
    return section("publications", "Publications",
                   f'Peer-reviewed papers in acoustics, robotics, and MEMS. Full list on '
                   f'<a href="https://scholar.google.com/citations?hl=en&amp;user={c.SCHOLAR_ID}" target="_blank" rel="noopener">Google Scholar</a>.',
                   inner)


def portfolio():
    filters = '<li><button type="button" class="filter-active" data-filter="*">All</button></li>' + join(
        f'<li><button type="button" data-filter="{k}">{label}</button></li>' for k, label in c.PORTFOLIO_FILTERS)
    items = []
    for i, p in enumerate(c.PORTFOLIO):
        info = (f'<h3>{p["title"]}</h3><p class="lb-date">{p["date"]}</p><p>{p["description"]}</p>'
                f'{tags(p.get("tech"))}'
                f'<div class="lb-row">{skill_labels(p.get("skills"), link=False, label=False)}{links_row(p.get("links"))}</div>')
        thumb = (f'<img src="{IMG}{p["image"]}" alt="{esc(p["title"])}" loading="lazy">'
                 f'<span class="portfolio-info"><span class="portfolio-title">{p["title"]}</span>'
                 f'{skill_icons(p.get("skills"))}'
                 f'<span class="portfolio-short">{p["short"]}</span>'
                 f'<span class="preview-link">{bi("zoom-in")}</span></span>')
        items.append(f'<div class="portfolio-item" data-filter="{p["filter"]}">'
                     f'{zoom(p["image"], p["title"], "portfolio", info, inner=thumb, cls="portfolio-content")}</div>')
    inner = f"""<ul class="portfolio-filters" aria-label="Filter projects">{filters}</ul>
<div class="portfolio-grid">
{join(items)}
</div>"""
    return section("portfolio", "Portfolio",
                   "A selection of industrial, research and coursework-based engineering projects spanning acoustics, "
                   "robotics, automation, and sustainable design. Select a project for details.", inner, alt=True)


def org_icons(orgs):
    """Organizer logos in the round card icon; two or more stack vertically."""
    imgs = join(f'<span class="card-icon card-icon--logo"><img src="{IMG}{src}" alt="{name}" title="{name}" loading="lazy"></span>'
                for src, name in orgs)
    return f'<div class="card-icons">{imgs}</div>'


def card(e, key, i, default_icon):
    """Award card: icon, title, meta, description, links, then the image frame."""
    desc = e.get("description") or []
    desc = join(f'<p class="card-desc">{d}</p>' for d in ([desc] if isinstance(desc, str) else desc))
    ic = e.get("icon", default_icon)
    return f"""<article class="entry-card">
  <div class="card-body">
    <div class="card-head">
      {org_icons(e["orgs"]) if e.get("orgs") else f'<span class="card-icon">{bi(ic)}</span>'}
      <div>
        <h4>{e["title"]}</h4>
        <p class="card-meta">{e["meta"]}</p>
      </div>
    </div>
    {desc}
    {links_row(e.get("links"))}
  </div>
  {media(e.get("images"), f"{key}-{i}", placeholder_icon=ic)}
</article>"""


def awards():
    cards = join(card(a, "award", i, "trophy") for i, a in enumerate(c.AWARDS))
    return section("awards", "Awards", "Academic honors and competition placements", f'<div class="card-grid">{cards}</div>')


def photo_row(photos, group):
    """One photo: shown whole with its caption. Several: a stacked deck like the award cards.
    Click to enlarge (and step through the stack)."""
    if not photos:
        return ""
    if len(photos) > 1:
        return media(photos, group, cls="vol-media")
    src, cap = photos[0]
    return (f'<div class="photos"><figure class="photo">{zoom(src, cap, group, f"<p>{cap}</p>", cls="photo-zoom")}'
            f'<figcaption>{cap}</figcaption></figure></div>')


def volunteering():
    rows = []
    for i, v in enumerate(c.VOLUNTEERING):
        logo = (f'<span class="vol-logo"><img src="{IMG}{v["logo"]}" alt="{v["alt"]}" loading="lazy"></span>'
                if v.get("logo") else "")
        desc = f'<p>{v["description"]}</p>' if v.get("description") else ""
        events = join(f"""<div class="vol-event">
      <h4>{ev["title"]}</h4>
      <p class="vol-org">{ev["meta"]}</p>
      {f'<p>{ev["description"]}</p>' if ev.get("description") else ""}
      {photo_row(ev.get("photos"), f"vol-{i}-{n}")}
    </div>""" for n, ev in enumerate(v.get("events", [])))
        events = f'<div class="vol-events">{events}</div>' if events else ""
        joined = " vol--joined" if v.get("joined") else ""
        rows.append(f"""<article class="vol{joined}">
  <div class="vol-meta">
    <p class="vol-date">{v["date"]}</p>
    {logo}
  </div>
  <div class="vol-body">
    <h3>{v["title"]}</h3>
    <p class="vol-org">{v["org"]}</p>
    {desc}
    {labeled("Technologies", tags(v.get("tech")))}
    {soft_labels(v.get("soft_skills"))}
    {photo_row(v.get("photos"), f"vol-{i}")}
    {events}
  </div>
</article>""")
    return section("volunteering", "Volunteering",
                   "Leadership, STEM mentorship and outreach, from the Virginia Tech MEGSC and WeLEAP Aerospace-Global "
                   "to student societies in Sri Lanka", f'<div class="vols">{join(rows)}</div>')


def skills():
    cards = join(f"""<article class="skill-card" id="skill-{x["key"]}">
  <div class="card-head">
    <span class="card-icon">{bi(x["icon"])}</span>
    <h3>{x["title"]}</h3>
  </div>
  <p>{x["text"]}</p>
  {tags(x["tools"])}
</article>""" for x in c.EXPERTISE)
    return section("skills", "Expertise &amp; Skills",
                   "Core areas of research and engineering expertise, with the software and tools used in each",
                   f'<div class="skill-grid">{cards}</div>')


def contact():
    """Closing block of the page (the Contact entry in the navigation): name, email, location, profile buttons."""
    links = {label: (ic, url) for ic, url, label in c.PROFILE_LINKS}
    new_tab = ' target="_blank" rel="noopener"'
    buttons = join(f'<a href="{links[l][1]}"{"" if links[l][1].startswith("mailto:") else new_tab} aria-label="{l}" '
                   f'title="{l}">{icon(links[l][0])}</a>' for l in c.CONTACT["links"])
    updated = last_updated()
    updated = f" · Last updated {updated}" if updated else ""
    return f"""<footer id="contact" class="contact">
  <div class="container">
    <div class="contact-inner">
      <div>
        <p class="contact-name">{SITE["full_name"]}</p>
        <p><a href="mailto:{SITE["email"]}">{SITE["email"]}</a></p>
        <p>{c.CONTACT["location"]}</p>
      </div>
      <div class="contact-links">
        {buttons}
      </div>
    </div>
    <p class="contact-legal">© {SITE["year"]} {SITE["name"]}{updated}</p>
  </div>
</footer>"""


SECTIONS = {
    "about": about, "news": news, "education": education,
    "experience": experience, "research": research, "publications": publications, "portfolio": portfolio,
    "awards": awards, "volunteering": volunteering, "skills": skills, "contact": contact,
}


def document():
    body = join(SECTIONS[sid]() for sid, _, _ in c.NAV if sid != "contact")
    return f"""<!DOCTYPE html>
<!-- GENERATED by src/build.py: edit src/content.py or src/build.py, not this file. -->
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{SITE["name"]} · Mechanical Engineering Ph.D. Student, Virginia Tech</title>
  <meta name="description" content="{SITE["description"]}">
  <meta name="keywords" content="{SITE["keywords"]}">
  <meta name="author" content="{SITE["full_name"]}">
  <meta name="theme-color" content="#861F41">
  <link rel="icon" href="{IMG}favicon.png">
  <link rel="stylesheet" href="assets/vendor/bootstrap-icons/bootstrap-icons.min.css">
  <link rel="stylesheet" href="assets/css/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{sidebar()}
<main id="main" class="main">
{body}
</main>
{contact()}
<a href="#about" id="scroll-top" class="scroll-top" aria-label="Back to top">{bi("arrow-up-short")}</a>
<dialog class="lightbox" aria-label="Enlarged image">
  <button class="lb-close" type="button" aria-label="Close">{bi("x-lg")}</button>
  <button class="lb-prev" type="button" aria-label="Previous image">{bi("chevron-left")}</button>
  <button class="lb-next" type="button" aria-label="Next image">{bi("chevron-right")}</button>
  <figure><img alt=""><figcaption></figcaption></figure>
</dialog>
<script src="assets/js/site.js"></script>
</body>
</html>
"""


def build():
    check_tags()
    check_skills()
    with open(ROOT / "index.html", "w", encoding="utf-8", newline="\n") as f:
        f.write(document())
    print("built index.html")


def sources_mtime():
    files = [*(ROOT / "src").glob("*.py"), *(ROOT / "data").glob("*.json")]
    return max(p.stat().st_mtime for p in files)


def serve(port=8000):
    build()
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT))
    server = http.server.ThreadingHTTPServer(("", port), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    print(f"serving http://localhost:{port}  (Ctrl+C to stop)", flush=True)
    seen = sources_mtime()
    try:
        while True:
            time.sleep(0.5)
            now = sources_mtime()
            if now != seen:
                seen = now
                # rebuild in a fresh interpreter so edited content modules are re-read
                subprocess.run([sys.executable, str(Path(__file__).resolve())], cwd=ROOT)
    except KeyboardInterrupt:
        server.shutdown()


if __name__ == "__main__":
    serve() if "--serve" in sys.argv else build()
