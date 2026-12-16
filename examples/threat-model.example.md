# Threat model example: password reset

A filled-in shape for what `threat-model` should produce.

## Asset and boundary

Asset: account takeover via reset. Boundary: unauthenticated internet user
to authenticated session. The email inbox is trusted; the browser is not.

## Abuse cases

1. Token guessing. Reset tokens must be long, random, single-use, and expire
   within one hour. Rate limit attempts per account and per IP.
2. Token leakage. Tokens in URLs end up in logs, history, and referrer
   headers. Strip them from logs, set a strict referrer policy on the reset
   page, and never load third-party resources there.
3. Account enumeration. The request form answers the same way whether or
   not the email exists, in copy and in timing.
4. Session fixation after reset. A successful reset invalidates every
   existing session and issues a fresh one.
5. Email bombing. Cap reset emails per account per hour, silently.

## Decisions recorded

- Reset link opens a page that requires a POST to confirm, so mail scanners
  prefetching links cannot burn the token.
- Support cannot reset passwords manually. No exceptions, no social
  engineering path.

## Open questions

- Do we notify the old email address when the password changes? Yes, and
  the notification contains no action link.
