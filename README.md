# Image AI Remover, separate pages version

Prepared locally on 2026-12-19. Nothing in this folder has been pushed to
GitHub or deployed. Push only after Ahmed approves the preview.

Live domain: https://imageairemover.com
GitHub repo: ahmedrazaqureshii/Image-Ai-Remover, branch main
Vercel project: image-ai-remover, auto-deploys from GitHub main

## What is in this folder

23 real pages, one folder per page, clean URLs, no hash routes:

- `index.html` home, `/`
- `tools/index.html`, `/tools/`
- `image-dimensions-editor/index.html`, `/image-dimensions-editor/`
- `image-file-optimizer/index.html`, `/image-file-optimizer/`
- `image-rounder/index.html`, `/image-rounder/`
- `image-format-converter/index.html`, `/image-format-converter/`
- `image-color-adjuster/index.html`, `/image-color-adjuster/`
- `image-filter-and-effects/index.html`, `/image-filter-and-effects/`
- `image-metadata-viewer/index.html`, `/image-metadata-viewer/`
- `about/index.html`, `/about/`
- `privacy-policy/index.html`, `/privacy-policy/`
- `terms-of-use/index.html`, `/terms-of-use/`
- `contact/index.html`, `/contact/`
- `how-to-remove-ai-metadata-from-an-image/index.html`
- `what-is-ai-metadata-in-an-image/index.html`
- `why-remove-ai-metadata-from-your-images/index.html`
- `free-ai-metadata-remover/index.html`
- `how-to-remove-ai-info-from-instagram-post/index.html`
- `how-to-remove-ai-modified-tag-from-pinterest/index.html`
- `how-to-convert-webp-to-jpg/index.html`
- `how-to-view-exif-metadata-online/index.html`
- `how-to-crop-image-in-a-circle/index.html`
- `how-to-remove-metadata-from-photo/index.html`

Plus:

- `assets/orange-cap.png`, the Before and After demo image, shared by home
- `robots.txt`, allows all, points to the sitemap
- `sitemap.xml`, 23 clean URLs, no hash URLs, lastmod 2026-12-19
- `admin/index.html` and `admin/config.yml`, Decap CMS dashboard at `/admin/`
- `api/auth.js` and `api/callback.js`, Vercel serverless GitHub OAuth for Decap
- `content/guides/*.md`, 10 guide content files Decap edits
- `content/pages/*.md`, 13 page and tool content files Decap edits
- `scripts/sync-content.py`, applies Decap title and meta edits to the HTML

Each HTML page carries its own title, meta description, canonical, Open
Graph and Twitter tags, JSON-LD schema for that page only, GTM-W87KR9L6,
Poppins, the black and white theme, header and footer with clean URL links,
and only the tool JavaScript that page needs. CSS and tool JS are inline in
each page, so a page works on its own. The one shared file is
`assets/orange-cap.png`.

## How to push to GitHub, after Ahmed approves

Push the whole contents of this folder to the root of the repo
`ahmedrazaqureshii/Image-Ai-Remover`, branch `main`, keeping the folder
structure exactly as it is. The old single `index.html` at the repo root is
replaced by the new home `index.html`, and the new folders, `admin/`,
`api/`, `assets/`, `content/`, `scripts/`, `robots.txt` and `sitemap.xml`
are added beside it. Vercel then auto-deploys from GitHub, no manual upload.

After the deploy, check https://imageairemover.com/, one tool page, one
guide page, https://imageairemover.com/sitemap.xml and
https://imageairemover.com/robots.txt before telling anyone it is live.

Old hash links like `https://imageairemover.com/#/tools` will land on the
home page, because hash routes no longer exist. Share the clean URLs from
now on.

## Decap CMS admin dashboard

Dashboard URL after deploy: https://imageairemover.com/admin/

Login is GitHub login. There is no separate admin password. Only a GitHub
account with write access to the repo can save changes.

### One time setup Ahmed must do himself

GitHub OAuth on Vercel needs a GitHub OAuth App and two Vercel environment
variables. The client secret goes in Vercel only, never in chat, never in
the repo, never in this folder.

1. GitHub, profile photo, Settings, Developer settings, OAuth Apps,
   New OAuth App.
2. Application name: `Image AI Remover Admin`
3. Homepage URL: `https://imageairemover.com`
4. Authorization callback URL, exact:
   `https://imageairemover.com/api/callback`
5. Register application, then Generate a new client secret. Copy the
   Client ID and the Client secret once.
6. Vercel, project `image-ai-remover`, Settings, Environment Variables.
   Add these two, for Production:
   - `OAUTH_CLIENT_ID`, the Client ID from GitHub
   - `OAUTH_CLIENT_SECRET`, the Client secret from GitHub
7. Redeploy the Vercel project once so the functions pick up the variables.
8. Open https://imageairemover.com/admin/ and sign in with GitHub.

`admin/config.yml` already points Decap at this setup:
backend github, repo ahmedrazaqureshii/Image-Ai-Remover, branch main,
base_url https://imageairemover.com, auth_endpoint api/auth.
`api/auth.js` sends the admin to GitHub, `api/callback.js` exchanges the
code and hands the token to Decap. Both read the two environment variables
above and contain no secrets.

Pattern source: Decap CMS backends overview, GitHub backend with an OAuth
proxy, https://decapcms.org/docs/backends-overview/ . Decap docs say
base_url is required with an external OAuth server, auth_endpoint is the
path appended to base_url, and the proxy handles the auth and callback
paths. Here both run as Vercel serverless functions on the same domain.

### What Ahmed can edit in Decap, and the honest limit

Decap collections:

- Guides, `content/guides`, 10 guides, new guides can be created
- Pages and Tools, `content/pages`, 13 pages, create is off so tool pages
  cannot be duplicated by accident

Each entry has SEO title, meta description, slug, path, FAQs and body text.
Tool JavaScript is not in these files, so editing them cannot break a tool.

Honest limit: the live pages are static HTML, and Decap edits the content
source files, not the HTML directly. Editing raw HTML inside Decap would be
awkward and risky, so it is not set up that way. After a Decap save commits
to GitHub:

- Title and meta description edits: run `python3 scripts/sync-content.py`
  in the repo and push again, or ask Muse to do it. The script updates
  the title, meta, Open Graph and Twitter tags in the matching HTML page.
- Body text and FAQ edits, and any brand new guide: the HTML page needs a
  rebuild before visitors see the change. Ask Muse to rebuild that page
  from the content file. Until then the edit is saved safely in GitHub but
  not live.

So Decap today is a safe content editor and record, not yet a one click
WordPress style publish button. Making body edits publish automatically
needs a small static site generator step in the Vercel build, which is a
separate decision for Ahmed.

Do not change slug or path on live pages in Decap. That changes the URL
the content maps to and breaks the sync.

## Submit the sitemap for SEO

Do this only after the separate pages version is live on the domain.

Google Search Console:

1. Open https://search.google.com/search-console and pick the
   imageairemover.com property. If there is no property yet, add it as a
   Domain property and verify with the DNS record Google gives you, added
   at Namecheap.
2. Left menu, Sitemaps.
3. Enter `sitemap.xml` and Submit. Full URL is
   https://imageairemover.com/sitemap.xml
4. Then URL Inspection, paste the home URL, Request Indexing. Repeat for
   /tools/ and the most important guide and tool pages, a few a day.

Bing Webmaster Tools:

1. Open https://www.bing.com/webmasters and sign in.
2. Add site https://imageairemover.com, or import it from Google Search
   Console if Bing offers that.
3. Sitemaps, Submit sitemap, enter
   https://imageairemover.com/sitemap.xml

Indexing and ranking take time. Submitting the sitemap helps Google find
the clean URLs, it does not guarantee visitors in any set week.
