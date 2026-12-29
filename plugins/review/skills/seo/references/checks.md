# SEO checks

Evaluate every numbered check. Record pass, fail, or n-a. Report only fails. Finding ID is `seo-<n>-<path>[:symbol]`.

Target Lighthouse SEO 100. A miss on these checks is a finding.

1. A public route missing `<title>` is [Fix first]. A missing description is a finding. Duplicate titles across routes are a finding. Static metadata on a dynamic route is a finding.
2. A missing or broken OG image, an image under 1200×630, or a missing `summary_large_image` is a finding. When launch relies on sharing, that is [Fix first].
3. An indexable public page that does not return HTTP 200 is a finding.
4. Navigation that depends on a JS click handler with no crawlable `<a href>` is a finding.
5. Leftover `Disallow: /` or site-wide `noindex` is [Fix first]. A missing or invalid `robots.txt` is a finding. A missing sitemap is a finding. A sitemap that lists scaffolding or gated routes is a finding. A missing canonical, a canonical that points at the wrong URL, or a canonical that points at `localhost` is a finding.
6. A default favicon is a finding. Missing SVG icon, `apple-touch-icon`, or default manifest names are findings.
7. Hover-only header submenus that crawlers or touch cannot reach are a finding.
8. A logged-in user shown "Sign up" is a finding.
9. A broken CTA route, a pricing page that disagrees with checkout, and a broken post-signup redirect are findings.
10. Analytics loaded twice, missing on pages, or render-blocking is a finding.
11. A blog or changelog missing RSS is a finding. Docs snippets missing a copy button are a finding.
