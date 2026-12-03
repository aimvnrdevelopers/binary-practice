# Binary Practice website

Static website for the Binary Practice Android app, hosted on GitHub Pages.

- Source: Markdown in `content/`, FAQ in `data/faq.yml`, settings in `config.yml`.
- Generated site: `docs/` (this is what GitHub Pages serves). Never edit it by hand.
- Facts about the app: `FACTS.md`. Update it first when the app changes.

## 1. Publish it (first time)

1. On GitHub, create a **public** repo named `binary-practice` under the `aimvnrdevelopers` account.
2. Put all files of this folder in the repo (drag and drop in the browser, or git):
   ```
   git init
   git add .
   git commit -m "Add Binary Practice website"
   git branch -M main
   git remote add origin https://github.com/aimvnrdevelopers/binary-practice.git
   git push -u origin main
   ```
3. Repo **Settings > Pages > Build and deployment**: Source = **Deploy from a branch**, Branch = **main**, Folder = **/docs**. Save.
4. After a minute the site is at `https://aimvnrdevelopers.github.io/binary-practice/`.
5. Tick **Enforce HTTPS** on the same page.

The privacy policy repo (`aim-vnr-legal`) is not touched.

## 2. Before you publish: do these

- [ ] Publish the site only when the version in `config.yml` (`app_version`, `app_build`) is live on Google Play. The pages describe that version.
- [ ] In `config.yml` set `release_date` to the real date it went live (the build warns until you do).
- [ ] Remove every `[CONFIRM]` marker in `FACTS.md` after checking it in the real app (the build warns until you do).
- [ ] Run `python build.py` and make sure it ends with "All checks passed".
- [ ] Add screenshots (see below).
- [ ] Check that every page matches the real app.

## 3. Change something and rebuild

You need Python 3.10 or newer.

```
pip install -r requirements.txt
python build.py            # builds docs/ and runs the checks
python build.py --serve    # also opens a local preview on http://localhost:8000/binary-practice/
```

Then commit and push `docs/` together with your changes. The build fails with a list of problems if a link is broken, a title is duplicated, JSON-LD is invalid, an outdated claim or a price appears, `FACTS.md`, `config.yml` and the changelog disagree about the version, or a required page or phrase (for example Vs Computer or Go Ad-Free) is missing. When the app changes, add the old sentence that became false to `FORBIDDEN` in `check.py`, and the new feature to `REQUIRED_TEXT`.

### Edit a page
Open the file in `content/`, change the text, rebuild. Each file starts with a header:

```
---
title: Page title
description: One or two sentences for search results (60 to 175 characters).
---
```

Write links as `/faq/` (starting with a slash). The build adds the base path.

### Add a learn article or blog post
- Learn: add `content/learn/<name>.md` with `title`, `description`, `summary`, `order`.
- Blog: add `content/blog/YYYY-MM-DD-<name>.md` with `title`, `description`, `summary`. The date in the file name is the publish date.

### Add a FAQ question
Add to `data/faq.yml`:
```
- q: Your question?
  a: Plain-text answer, no Markdown.
```
It shows on the FAQ page and in the FAQ structured data.

### Screenshots on the home page
Put PNG, JPG or WebP files in `static/img/screenshots/`, for example `1-minute-challenge.png`. They appear on the home page in file-name order, and the part of the name after the number becomes the alt text. Keep each under about 200 KB.

## 4. After publishing

1. **Google Search Console**: add the site as a URL-prefix property `https://aimvnrdevelopers.github.io/binary-practice/`. Verify with the HTML tag method (add the meta tag to `templates/base.html`), then submit `sitemap.xml`.
2. **Bing Webmaster Tools**: import from Search Console, then check the sitemap.
3. Add the website link to the Play Store listing (Play Console, Store settings, Store listing contact details, Website).
4. Add the site to your Google Play description and to your profiles.

## 5. Each app release

1. Update `FACTS.md`.
2. Update the matching pages, `data/faq.yml` and `content/changelog.md`.
3. Change `last_updated` in `config.yml`.
4. `python build.py`, commit, push.

## 6. Custom domain later

In `config.yml` set `site_url: https://yourdomain.com` and `base_path: ""`, rebuild, and add the domain in repo Settings > Pages (GitHub creates the `CNAME` file; keep it in `static/` too so rebuilds do not delete it).