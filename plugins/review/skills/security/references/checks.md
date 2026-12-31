# Security checks

Evaluate every numbered check. Record pass, fail, or n-a. Report only fails. Finding ID is `security-<n>-<path>[:symbol]`.

Committed secrets, env files, debug output, and lockfile pinning belong in `release`. Skip those checks here.

Lighthouse Best Practices includes HTTPS headers, CSP, and safe cross-origin links. Those checks live here.

1. [Fix first] Auth and access control. Every private route and API checks the signed-in user on the server. Missing role or ownership checks, IDOR on a record id, and a JWT or session with no expiry or weak verification are blockers.
2. Input validation and mass assignment. Parse untyped API input with a schema at the boundary. Reject extra fields and illegal values. Spreading a raw request body into a database write is a finding.
3. [Fix first] Injection and unsafe sinks. Flag `dangerouslySetInnerHTML`, `innerHTML`, or unescaped HTML templates. Flag raw SQL string concatenation. Flag shell `exec`, `execSync`, or `system` with user input. Flag path traversal with `../` in file paths. Flag open redirects from unvalidated URLs. Flag SSRF from fetching user-supplied URLs. Flag unsafe deserialization. Flag CSRF on state-changing cookie-auth endpoints.
4. Rate limiting and webhooks. Login, password reset, OTP, and other guessable endpoints need brute-force protection. Verify a webhook signature before trusting the payload.
5. File uploads. Validate file type, size, storage path, and execution permissions on the server.
6. Headers and cookies. [Fix first] Never combine CORS `Access-Control-Allow-Origin: *` with credentials. Restrict CORS to known origins. Set CSP, HSTS, COOP, and clickjacking protection with `X-Frame-Options` or CSP `frame-ancestors`. Session cookies use `HttpOnly`, `Secure`, and `SameSite`.
7. Set `rel="noopener"` on `target="_blank"` links and restrict cross-origin `postMessage` / window access.
8. Dependencies. Flag a known-vulnerable package.
9. Trust boundary. The server must not trust a client-supplied id, price, role, or permission. A client check alone is a finding.
10. Deny by default. Defaults deny. A missing auth or validation check fails closed.
