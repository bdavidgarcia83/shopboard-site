# shopboardhq.com

The ShopBoard marketing site. Plain HTML, no server code. Every page has English and Spanish; the EN/ES switch remembers the choice in the browser.

- `build.py`: all page text (English and Spanish side by side), the price tables (`TIERS`, `MODULES`) and the search metadata. Edit it, then run `python3 build.py` to rewrite the pages and `sitemap.xml`.
- Prices must match ShopBoard's catalog (app spec 24; database tables `prices`, `offers`, `offer_products`). Change them in the app first.
- `assets/shots/`: real app screenshots from a sample company (`hero`, `board`, `schedule`, `timecard`, `chat`, `safety`, `home`; .webp, .png or .jpg). A screenshot appears on the site only when its file is there. Never use real company, customer or employee data.
- `assets/og-image.png`, `assets/logo-512.png`: link-preview image and logo for search results.
- `robots.txt`, `sitemap.xml`: for search engines.
- `index.html`, `features.html`, `pricing.html`, `faq.html`, `privacy.html`: generated pages.
- `assets/site.css`, `assets/site.js`: styles, language switch and the waitlist form.
- `assets/fonts/`: Saira and Inter, served from this site (no Google Fonts). Licenses included.
- `favicon.svg`: the SB app icon.

The waitlist form posts to the ShopBoard Supabase project (`waitlist` table, insert-only for the public).

Hostinger pulls this repo into `public_html` for shopboardhq.com. Pushing to `main` updates the live site.
