# Amithafz Psychology website

## Publish (5 minutes)
1. github.com > New repository (Public), e.g. `psychology`.
2. "uploading an existing file" > drag in everything from this unzipped folder > Commit. (If `.nojekyll` is hidden on your computer, that's fine.)
3. Settings > Pages > Source: *Deploy from a branch* > `main` / `(root)` > Save.
4. Live at `https://<username>.github.io/psychology/`

## Edit
Open `build.py`, change the CONFIG block at the top (SITE_URL, EMAIL, SOCIAL, TEAM, ARTICLES), run `python3 build.py`, upload the changed files.
For an article thumbnail, paste the YouTube video ID: in `youtube.com/watch?v=abc123XYZ` the ID is `abc123XYZ`.

## Before launch
- [ ] Set SITE_URL (canonical, hreflang and sitemap depend on it)
- [ ] Replace hello@example.com and the social links
- [ ] Add real counsellor profiles, qualifications, articles
- [ ] Confirm course names and syllabi (sample content)
- [ ] Have a native speaker review Sinhala and Tamil text
- [ ] Add the site to Google Search Console and Bing Webmaster Tools (Bing feeds several chatbots), submit sitemap.xml
- [ ] robots.txt and llms.txt are only read from a domain root: they take full effect with a custom domain or a `<username>.github.io` repo
