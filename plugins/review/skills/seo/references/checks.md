# SEO checks

Target Lighthouse SEO 100. A miss on these checks is a finding.

- A public route missing `<title>` is [Fix first]. A missing description is a finding. Duplicate titles across routes are a finding. Static metadata on a dynamic route is a finding.
- A missing or broken OG image, an image under 1200×630, or a missing `summary_large_image` is a finding. When launch relies on sharing, that is [Fix first].
- An indexable public page that does not return HTTP 200 is a finding.
- Navigation that depends on a JS click handler with no crawlable `<a href>` is a finding.
- Leftover `Disallow: /` or site-wide `noindex` is [Fix first]. A missing or invalid `robots.txt` is a finding. A missing sitemap is a finding. A sitemap that lists scaffolding or gated routes is a finding. A missing canonical, a canonical that points at the wrong URL, or a canonical that points at `localhost` is a finding.
- A default favicon is a finding. Missing SVG icon, `apple-touch-icon`, or default manifest names are findings.
- Hover-only header submenus that crawlers or touch cannot reach are a finding.
- A logged-in user shown "Sign up" is a finding.
- A broken CTA route, a pricing page that disagrees with checkout, and a broken post-signup redirect are findings.
- Analytics loaded twice, missing on pages, or render-blocking is a finding.
- A blog or changelog missing RSS is a finding. Docs snippets missing a copy button are a finding.
