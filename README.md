# ShowRoom Doctor Z Inc. website (static)

Single-page-plus-government, mobile-first, accessible site for ShowRoom Doctor Z Inc., Clovis, CA. Plain HTML and CSS.

- `build.py` generates `index.html`, `government.html`, `404.html` and `sitemap.xml`.
- Canonical URL is https://showroomdrz.com/
- Hosting: GitHub Pages (free), custom domain in the `CNAME` file.

To rebuild after editing facts in `build.py`:

    python3 build.py


## Hosting
GitHub Pages (free): Settings > Pages > Deploy from branch `main` / root.

To use showroomdrz.com: (1) in Settings > Pages > Custom domain enter `showroomdrz.com` and Save (this adds a `CNAME` file); do this right before the DNS switch, because after it the github.io address redirects to showroomdrz.com. (2) Change DNS at the DNS host:
- Apex `@` A records: 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153
- Apex `@` AAAA records (optional): 2606:50c0:8000::153, 2606:50c0:8001::153, 2606:50c0:8002::153, 2606:50c0:8003::153
- `www` CNAME -> `jz-ctrl.github.io`
- Remove the existing Shopify records for the apex and www. Keep MX and TXT (email) records.
(3) Tick Enforce HTTPS once it becomes available (up to 24 hours).
