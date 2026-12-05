# Wild & Resourceful

Blog site for wildandresourceful.com, hosted on Cloudflare Pages (deploys automatically on every push to `main`).

## Adding a post
1. Add `_src/posts/<slug>.html`: a JSON header inside `<!-- -->` (slug, cat, date, read, title, dek, tags, photo, photoCaption, next), then the post body in HTML.
2. Run `python3 _src/build.py`. It rebuilds every page, `posts.json`, `sitemap.xml` and `robots.txt`.
3. Commit and push. Cloudflare publishes it in about a minute.

Categories: Outdoors, Tech, Trades, Shopping, AI, Deals, Travel.
Newsletter: official MailerLite Universal embed in `assets/mailerlite.js` (account 2849148), with form `0EYfuG` rendered by `_src/build.py`. Edit form fields, verification and confirmation settings in MailerLite; do not restore a custom POST handler.

About, Contact, Privacy and Affiliate Disclosure page content lives in `_src/pages/`. Rebuilding updates those pages and the sitemap. Local stock photo sources are listed in `PHOTO-SOURCES.txt`.
