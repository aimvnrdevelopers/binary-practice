#!/usr/bin/env python3
"""Builds the Binary Practice website into docs/ (what GitHub Pages serves).

Usage:
    pip install -r requirements.txt
    python build.py            # build, then run the checks
    python build.py --serve    # build, then serve docs/ on http://localhost:8000

Content lives in content/ (Markdown with a small header), the FAQ in
data/faq.yml, settings in config.yml. Never edit docs/ by hand.
"""
import datetime
import hashlib
import html
import http.server
import json
import re
import shutil
import socketserver
import sys
from pathlib import Path

import markdown
import yaml
from jinja2 import Environment, FileSystemLoader

ROOT = Path(__file__).parent
OUT = ROOT / "docs"
IMG_EXT = {".png", ".jpg", ".jpeg", ".webp"}

NAV = [
    {"label": "Modes", "url": "/modes/"},
    {"label": "How it works", "url": "/how-it-works/"},
    {"label": "Learn", "url": "/learn/"},
    {"label": "FAQ", "url": "/faq/"},
    {"label": "Blog", "url": "/blog/"},
]


def load_yaml(path):
    return yaml.safe_load(Path(path).read_text(encoding="utf-8"))


def split_front_matter(text):
    if not text.startswith("---\n"):
        return {}, text
    end = text.index("\n---\n", 4)
    return yaml.safe_load(text[4:end]) or {}, text[end + 5:]


def as_date(value, default):
    if isinstance(value, datetime.datetime):
        return value.date()
    if isinstance(value, datetime.date):
        return value
    if isinstance(value, str):
        return datetime.date.fromisoformat(value)
    return default


def slugify(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def url_for(rel):
    """content/modes/minute-challenge.md -> /modes/minute-challenge/"""
    parts = list(rel.with_suffix("").parts)
    if parts[-1] == "index":
        parts = parts[:-1]
    elif parts[0] == "blog":
        parts[-1] = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", parts[-1])
    return "/" + "/".join(parts) + ("/" if parts else "")


def load_pages(site):
    md = markdown.Markdown(extensions=["tables", "fenced_code", "toc", "attr_list", "sane_lists"])
    env = Environment(autoescape=False)
    pages = []
    for path in sorted((ROOT / "content").rglob("*.md")):
        rel = path.relative_to(ROOT / "content")
        fm, body = split_front_matter(path.read_text(encoding="utf-8"))
        url = "/404.html" if rel.as_posix() == "404.md" else url_for(rel)
        body = env.from_string(body).render(site=site)
        md.reset()
        body_html = md.convert(body)
        # Wide tables scroll inside their own box instead of the whole page.
        body_html = re.sub(r"<table>", '<div class="table-wrap"><table>', body_html)
        body_html = body_html.replace("</table>", "</table></div>")

        name = rel.name
        m = re.match(r"^(\d{4}-\d{2}-\d{2})-", name)
        file_date = datetime.date.fromisoformat(m.group(1)) if m else None
        updated = as_date(fm.get("updated"), site["last_updated"])
        published = as_date(fm.get("published"), file_date or updated)

        section = url.strip("/").split("/")[0] if url not in ("/", "/404.html") else ""
        is_index = url == f"/{section}/" if section else False
        title = fm["title"]
        pages.append({
            "title": title,
            "title_tag": fm.get("title_tag") or (title if url == "/" else f"{title} | {site['name']}"),
            "description": " ".join(str(fm["description"]).split()),
            "summary": fm.get("summary", ""),
            "url": url,
            "section": section,
            "is_index": is_index,
            "is_article": bool(section in ("learn", "blog") and not is_index),
            "order": fm.get("order", 100),
            "template": fm.get("template", "page.html"),
            "children": fm.get("children"),
            "faq": bool(fm.get("faq")),
            "body_html": body_html,
            "published": published,
            "updated": updated,
            "canonical": site["site_url"] + (url if url != "/404.html" else "/"),
            "src": rel.as_posix(),
        })
    return pages


def breadcrumbs(page, pages):
    if page["url"] in ("/", "/404.html"):
        return []
    crumbs = [{"name": "Home", "url": "/"}]
    if page["section"] and not page["is_index"]:
        idx = next((p for p in pages if p["url"] == f"/{page['section']}/"), None)
        if idx:
            crumbs.append({"name": idx["title"], "url": idx["url"]})
    crumbs.append({"name": page["title"], "url": page["url"]})
    return crumbs


def children_of(page, pages):
    if not page["children"]:
        return []
    kids = [p for p in pages if p["section"] == page["children"] and not p["is_index"]]
    if page["children"] == "blog":
        return sorted(kids, key=lambda p: p["published"], reverse=True)
    return sorted(kids, key=lambda p: (p["order"], p["title"]))


def screenshots(site):
    folder = ROOT / "static" / "img" / "screenshots"
    items = []
    if folder.is_dir():
        from PIL import Image
        for f in sorted(folder.iterdir()):
            if f.suffix.lower() in IMG_EXT:
                with Image.open(f) as im:
                    w, h = im.size
                label = re.sub(r"^\d+[-_]?", "", f.stem).replace("-", " ").replace("_", " ").strip()
                items.append({
                    "src": f"/img/screenshots/{f.name}",
                    "alt": f"Screenshot of {site['name']}: {label}" if label else f"Screenshot of {site['name']}",
                    "w": w, "h": h,
                })
    return items


def jsonld_for(page, site, crumbs, faq_items):
    graph = []
    if page["url"] == "/":
        graph.append({
            "@type": "MobileApplication",
            "@id": site["site_url"] + "/#app",
            "name": site["name"],
            "description": " ".join(site["definition"].split()),
            "applicationCategory": "EducationalApplication",
            "operatingSystem": "Android",
            "inLanguage": "en",
            "url": site["site_url"] + "/",
            "downloadUrl": site["play_url"],
            "installUrl": site["play_url"],
            "image": site["site_url"] + "/img/logo-512.png",
            "isAccessibleForFree": True,
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
            "author": {"@type": "Organization", "name": site["developer"], "email": site["email"]},
            "featureList": [
                "Practise binary, octal, decimal and hexadecimal conversions",
                "Per Question 10s, Minute Challenge, Questions Challenge and No Rules modes",
                "Training mode with your own conversions, level and number range",
                "Vs Computer: race a bot through six levels from Grasshopper to GLORY",
                "Vs Friend for two players on one phone",
                "Three themes: Hacker, Freeze and Neon Mixtape",
                "Optional Go Ad-Free subscription removes all ads",
                "No account needed and works offline",
            ],
        })
        graph.append({
            "@type": "WebSite", "name": site["name"], "url": site["site_url"] + "/",
            "inLanguage": "en",
        })
    if page["faq"]:
        graph.append({
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": q["q"],
                 "acceptedAnswer": {"@type": "Answer", "text": q["a"]}}
                for q in faq_items
            ],
        })
    if page["is_article"]:
        graph.append({
            "@type": "Article",
            "headline": page["title"],
            "description": page["description"],
            "datePublished": page["published"].isoformat(),
            "dateModified": page["updated"].isoformat(),
            "mainEntityOfPage": page["canonical"],
            "image": site["site_url"] + "/img/og-image.png",
            "author": {"@type": "Organization", "name": site["developer"]},
            "publisher": {"@type": "Organization", "name": site["developer"]},
            "inLanguage": "en",
        })
    if crumbs:
        graph.append({
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": c["name"],
                 "item": site["site_url"] + c["url"]}
                for i, c in enumerate(crumbs)
            ],
        })
    if not graph:
        return ""
    text = json.dumps({"@context": "https://schema.org", "@graph": graph},
                      ensure_ascii=False, indent=2)
    return text.replace("</", "<\\/")


def rewrite_base(text, base):
    """Pages are written with root-relative links (/faq/). Put the base path
    in front of them, so the site also works under /repo-name/."""
    if not base:
        return text
    return re.sub(r'(href|src)="/(?!/)', lambda m: f'{m.group(1)}="{base}/', text)


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def build():
    site = load_yaml(ROOT / "config.yml")
    site["definition"] = " ".join(site["definition"].split())
    base = site["base_path"].rstrip("/")
    site["site_url"] = site["site_url"].rstrip("/")
    faq = load_yaml(ROOT / "data" / "faq.yml")
    answer_env = Environment(autoescape=False)
    for q in faq:
        q["id"] = slugify(q["q"])[:60]
        q["a"] = answer_env.from_string(q["a"]).render(site=site)

    pages = load_pages(site)
    env = Environment(loader=FileSystemLoader(str(ROOT / "templates")), autoescape=True)
    # Changes whenever the CSS changes, so browsers never show a stale stylesheet.
    env.globals["css_version"] = hashlib.md5(
        (ROOT / "static" / "css" / "style.css").read_bytes()).hexdigest()[:8]

    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    shutil.copytree(ROOT / "static", OUT, dirs_exist_ok=True)
    write(OUT / ".nojekyll", "")

    shots = screenshots(site)
    for page in pages:
        crumbs = breadcrumbs(page, pages)
        ctx = {
            "site": site, "page": page, "nav": NAV, "crumbs": crumbs,
            "children": children_of(page, pages),
            "faq_items": faq if page["faq"] else [],
            "screenshots": shots if page["url"] == "/" else [],
            "jsonld": jsonld_for(page, site, crumbs, faq),
        }
        if page["url"] == "/404.html":
            tpl, target, ctx["jsonld"] = "404.html", OUT / "404.html", ""
        else:
            tpl = page["template"]
            target = OUT / page["url"].strip("/") / "index.html" if page["url"] != "/" else OUT / "index.html"
        text = env.get_template(tpl).render(**ctx)
        write(target, rewrite_base(text, base))

    live = [p for p in pages if p["url"] != "/404.html"]

    # sitemap.xml
    urls = "".join(
        f"  <url><loc>{html.escape(site['site_url'] + p['url'])}</loc>"
        f"<lastmod>{p['updated'].isoformat()}</lastmod></url>\n"
        for p in sorted(live, key=lambda p: p["url"])
    )
    write(OUT / "sitemap.xml",
          '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")

    # robots.txt: everyone is welcome, search and AI crawlers included.
    write(OUT / "robots.txt",
          f"User-agent: *\nAllow: /\n\nSitemap: {site['site_url']}/sitemap.xml\n")

    # llms.txt: a plain summary of the site for AI tools.
    def line(p):
        desc = p["summary"] or p["description"]
        return f"- [{p['title']}]({site['site_url']}{p['url']}): {desc}"

    sections = [
        ("Start here", ["/", "/how-it-works/", "/faq/", "/about/"]),
    ]
    by_url = {p["url"]: p for p in live}
    out = [f"# {site['name']}", "", f"> {site['definition']}", "",
           "Android only. Free, with ads (Google AdMob). An optional subscription, Go Ad-Free, removes the ads. No account. English.", ""]
    for head, urls_ in sections:
        out += [f"## {head}"] + [line(by_url[u]) for u in urls_ if u in by_url] + [""]
    for head, sec in [("Game modes", "modes"), ("Learn number-system conversions", "learn"),
                      ("Blog", "blog")]:
        items = [p for p in live if p["section"] == sec and not p["is_index"]]
        items = sorted(items, key=(lambda p: p["published"]) if sec == "blog" else (lambda p: (p["order"], p["title"])),
                       reverse=(sec == "blog"))
        if items:
            out += [f"## {head}"] + [line(p) for p in items] + [""]
    out += ["## Reference"] + [line(by_url[u]) for u in ["/glossary/", "/changelog/"] if u in by_url]
    out += ["", "## Links",
            f"- Google Play: {site['play_url']}",
            f"- Privacy policy: {site['privacy_url']}",
            f"- Contact: {site['email']}", ""]
    write(OUT / "llms.txt", "\n".join(out))

    # Atom feed for the blog.
    posts = sorted([p for p in live if p["section"] == "blog" and not p["is_index"]],
                   key=lambda p: p["published"], reverse=True)
    entries = ""
    for p in posts:
        entries += (
            "  <entry>\n"
            f"    <title>{html.escape(p['title'])}</title>\n"
            f"    <link href=\"{html.escape(site['site_url'] + p['url'])}\"/>\n"
            f"    <id>{html.escape(site['site_url'] + p['url'])}</id>\n"
            f"    <published>{p['published'].isoformat()}T00:00:00Z</published>\n"
            f"    <updated>{p['updated'].isoformat()}T00:00:00Z</updated>\n"
            f"    <summary>{html.escape(p['description'])}</summary>\n"
            "  </entry>\n")
    feed_updated = (posts[0]["updated"] if posts else site["last_updated"]).isoformat()
    write(OUT / "feed.xml",
          '<?xml version="1.0" encoding="utf-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom">\n'
          f"  <title>{html.escape(site['name'])} blog</title>\n"
          f"  <link href=\"{site['site_url']}/blog/\"/>\n"
          f"  <link rel=\"self\" href=\"{site['site_url']}/feed.xml\"/>\n"
          f"  <id>{site['site_url']}/blog/</id>\n"
          f"  <updated>{feed_updated}T00:00:00Z</updated>\n" + entries + "</feed>\n")

    if "TBD" in str(site.get("release_date", "TBD")):
        print("WARNING: config.yml release_date is still TBD. Set the release date.")
    print(f"Built {len(pages)} pages into {OUT}")
    return site


def serve():
    import os
    site = load_yaml(ROOT / "config.yml")
    base = site["base_path"].rstrip("/")
    os.chdir(ROOT)

    class Handler(http.server.SimpleHTTPRequestHandler):
        def translate_path(self, path):
            if base and path.startswith(base):
                path = path[len(base):] or "/"
            return super().translate_path(path)

        def __init__(self, *a, **k):
            super().__init__(*a, directory=str(OUT), **k)

    with socketserver.TCPServer(("", 8000), Handler) as httpd:
        print(f"Open http://localhost:8000{base}/")
        httpd.serve_forever()


if __name__ == "__main__":
    build()
    import check
    problems = check.run()
    if "--serve" in sys.argv or "--server" in sys.argv:
        if problems:
            print("Serving the preview anyway. Fix the problems before you publish.")
        serve()
    elif problems:
        sys.exit(1)