# shopboardhq.com

The ShopBoard marketing site. Plain HTML, no server code. Every page has English and Spanish; the EN/ES switch remembers the choice in the browser.

- `build.py`: all page text (English and Spanish side by side). Edit it, then run `python3 build.py` to rewrite the pages.
- `index.html`, `features.html`, `pricing.html`, `faq.html`, `privacy.html`: generated pages.
- `assets/site.css`, `assets/site.js`: styles, language switch and the waitlist form.
- `assets/fonts/`: Saira and Inter, served from this site (no Google Fonts). Licenses included.
- `favicon.svg`: the SB app icon.

The waitlist form posts to the ShopBoard Supabase project (`waitlist` table, insert-only for the public).

Hostinger pulls this repo into `public_html` for shopboardhq.com. Pushing to `main` updates the live site.
