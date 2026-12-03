"""Checks the built site in docs/. Run by build.py; fails the build on problems."""
import json
import re
from pathlib import Path

import lxml.html
import yaml

ROOT = Path(__file__).parent
OUT = ROOT / "docs"

# Wrong or outdated claims that must never appear anywhere on the site:
# in page text, in the JSON-LD, in llms.txt or in the feed. Matching is not
# case sensitive. Add a phrase here whenever the app changes and an old
# sentence would become false.
FORBIDDEN = [
    # Placeholders and leftovers
    "{{", "{%", "TODO", "lorem", "TBD",
    # Old build wording
    "every 20 questions",
    # Platforms the app is not on
    "available on iOS", "App Store",
    # The app has one optional subscription (Go Ad-Free)
    "subscription required", "no subscription", "no in-app purchase",
    "no in app purchase", "no purchases", "without any purchase",
    # The app has three themes
    "neon is the only", "only theme", "only one theme",
    # The app is portrait only
    "works in landscape", "supports landscape", "landscape and portrait",
    "portrait and landscape",
]

# Prices are set and shown by Google Play. A page may show only the India prices
# listed in config.yml (price_monthly, price_yearly), which must also be in FACTS.md.
PRICE_PATTERN = re.compile(
    r"[$€£₹]\s?\d|\b(?:USD|INR|EUR)\s?\d|\d\s?(?:USD|INR|EUR|rupees|dollars)\b",
    re.IGNORECASE,
)

# Pages and text that must exist, so a new feature cannot be forgotten.
# Paths are relative to docs/. "{app_version}" is filled in from config.yml.
REQUIRED_FILES = ["modes/vs-computer/index.html"]
REQUIRED_TEXT = {
    "index.html": ["Vs Computer", "Go Ad-Free"],
    "faq/index.html": ["Go Ad-Free", "Vs Computer", "GLORY"],
    "modes/multi-player/index.html": ["Vs Friend", "Vs Computer"],
    "how-it-works/index.html": ["Hacker", "Freeze", "Neon Mixtape"],
    "changelog/index.html": ["Version {app_version}"],
    "llms.txt": ["Go Ad-Free", "Vs Computer"],
}


def facts_problems(site):
    """FACTS.md, config.yml and the changelog must say the same thing."""
    problems = []
    path = ROOT / "FACTS.md"
    if not path.exists():
        return ["FACTS.md is missing"]
    facts = path.read_text(encoding="utf-8")

    match = re.search(r"\*\*(\d+\.\d+\.\d+) \(build (\d+)\)\*\*", facts)
    if not match:
        problems.append("FACTS.md: cannot find the live version line")
    else:
        version, build = match.group(1), int(match.group(2))
        if version != str(site.get("app_version")) or build != int(site.get("app_build", -1)):
            problems.append(
                f"FACTS.md says {version} (build {build}) but config.yml says "
                f"{site.get('app_version')} (build {site.get('app_build')})"
            )

    for key in ["name", "developer", "email", "package", "play_url", "privacy_url", "site_url"]:
        if str(site[key]) not in facts:
            problems.append(f"FACTS.md does not contain config.yml {key}: {site[key]}")

    for key in ["price_monthly", "price_yearly"]:
        if site.get(key) and str(site[key]) not in facts:
            problems.append(f"FACTS.md does not contain config.yml {key}: {site[key]}")

    left = facts.count("[CONFIRM]")
    if left:
        print(f"WARNING: FACTS.md still has {left} [CONFIRM] marker(s). "
              "Check them in the real app before you publish.")
    return problems


def changelog_problems(site, docs):
    """The newest changelog entry must be the live version."""
    page = OUT / "changelog" / "index.html"
    if page not in docs:
        return []
    body = docs[page][1].text_content()
    match = re.search(r"Version (\d+\.\d+\.\d+), build (\d+)", body)
    if not match:
        return ["changelog: no 'Version x.y.z, build n' entry found"]
    if match.group(1) != str(site.get("app_version")) or int(match.group(2)) != int(site.get("app_build", -1)):
        return [f"changelog: newest entry is {match.group(1)} (build {match.group(2)}) "
                f"but config.yml says {site.get('app_version')} (build {site.get('app_build')})"]
    return []


def run():
    site = yaml.safe_load((ROOT / "config.yml").read_text(encoding="utf-8"))
    base = site["base_path"].rstrip("/")
    problems = []
    files = sorted(OUT.rglob("*.html"))
    ids = {}
    docs = {}
    for f in files:
        text = f.read_text(encoding="utf-8")
        doc = lxml.html.fromstring(text)
        docs[f] = (text, doc)
        ids[f] = set(doc.xpath("//@id"))

    def target_file(href):
        path = href.split("#")[0].split("?")[0]
        if base and path.startswith(base):
            path = path[len(base):] or "/"
        if not path.startswith("/"):
            return None
        local = OUT / path.lstrip("/")
        if path.endswith("/"):
            local = local / "index.html"
        return local

    def scan_text(label, text):
        lowered = text.lower()
        for bad in FORBIDDEN:
            if bad.lower() in lowered:
                problems.append(f"{label}: forbidden text {bad!r}")
        for allowed in (site.get("price_monthly"), site.get("price_yearly")):
            if allowed:
                text = text.replace(str(allowed), "")
        price = PRICE_PATTERN.search(text)
        if price:
            problems.append(f"{label}: a price is written on the page ({price.group(0)!r}); "
                            "only the prices in config.yml may be written on a page")

    titles, descs = {}, {}
    for f, (text, doc) in docs.items():
        rel = f.relative_to(OUT).as_posix()
        h1s = doc.xpath("//h1")
        if len(h1s) != 1:
            problems.append(f"{rel}: {len(h1s)} h1 elements (need exactly 1)")
        title = (doc.xpath("//title/text()") or [""])[0].strip()
        desc = (doc.xpath("//meta[@name='description']/@content") or [""])[0].strip()
        if not title or len(title) > 75:
            problems.append(f"{rel}: title missing or too long ({len(title)}): {title!r}")
        if not 60 <= len(desc) <= 175:
            problems.append(f"{rel}: description length {len(desc)} (want 60-175)")
        if rel != "404.html":
            if title in titles:
                problems.append(f"{rel}: same title as {titles[title]}")
            if desc in descs:
                problems.append(f"{rel}: same description as {descs[desc]}")
            titles[title], descs[desc] = rel, rel
        canonical = doc.xpath("//link[@rel='canonical']/@href")
        if not canonical or not canonical[0].startswith(site["site_url"]):
            problems.append(f"{rel}: bad canonical {canonical}")
        for img in doc.xpath("//img"):
            if img.get("alt") is None:
                problems.append(f"{rel}: image without alt: {img.get('src')}")
        for script in doc.xpath("//script[@type='application/ld+json']"):
            try:
                json.loads(script.text)
            except ValueError as e:
                problems.append(f"{rel}: invalid JSON-LD ({e})")
            else:
                scan_text(f"{rel} (JSON-LD)", script.text)
        for el in doc.xpath("//*[@href or @src]"):
            link = el.get("href") or el.get("src")
            if re.match(r"^(https?:|mailto:|tel:|data:)", link):
                continue
            if link.startswith("#"):
                if link[1:] not in ids[f]:
                    problems.append(f"{rel}: broken anchor {link}")
                continue
            tgt = target_file(link)
            if tgt is None:
                problems.append(f"{rel}: link not root-relative: {link}")
            elif not tgt.exists():
                problems.append(f"{rel}: broken link {link}")
            elif "#" in link and tgt.suffix == ".html":
                if link.split("#")[1] not in ids.get(tgt, set()):
                    problems.append(f"{rel}: broken anchor {link}")
        scan_text(rel, doc.text_content())

    sitemap = (OUT / "sitemap.xml").read_text(encoding="utf-8")
    for loc in re.findall(r"<loc>(.*?)</loc>", sitemap):
        tgt = target_file(loc[len(site["site_url"]):] or "/")
        if tgt is None or not tgt.exists():
            problems.append(f"sitemap: {loc} has no page")

    for name in ["robots.txt", "llms.txt", "feed.xml", ".nojekyll", "404.html"]:
        if not (OUT / name).exists():
            problems.append(f"missing {name}")
    for name in ["llms.txt", "feed.xml"]:
        if (OUT / name).exists():
            scan_text(name, (OUT / name).read_text(encoding="utf-8"))

    for name in REQUIRED_FILES:
        if not (OUT / name).exists():
            problems.append(f"missing page {name}")
    for name, phrases in REQUIRED_TEXT.items():
        path = OUT / name
        if not path.exists():
            continue  # already reported above when it is a required file
        content = path.read_text(encoding="utf-8")
        for phrase in phrases:
            phrase = phrase.format(app_version=site.get("app_version"))
            if phrase not in content:
                problems.append(f"{name}: must mention {phrase!r}")

    problems += facts_problems(site)
    problems += changelog_problems(site, {f: v for f, v in docs.items()})

    if problems:
        print(f"{len(problems)} problem(s):")
        for p in problems:
            print("  -", p)
    else:
        print(f"All checks passed ({len(files)} pages).")
    return problems