# shopboardhq.com

The ShopBoard waitlist site. Plain HTML, no build step.

- `index.html`: the page. The waitlist form posts to the ShopBoard Supabase project (`waitlist` table, insert-only for the public).
- `favicon.svg`: the SB app icon.

Hostinger pulls this repo into `public_html` for shopboardhq.com. Pushing to `main` updates the live site once auto-deploy is on.
