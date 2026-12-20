# Security notes
- **Leaked key (critical):** a Groq key was in `Ai Assitant/.env.example`. Replaced with a placeholder. You must revoke it at Groq.
- **Staff names:** `Ai Assitant/Techers.txt` and `knowledge.json` contain teacher names and are publicly downloadable from GitHub Pages. Left in place because the AI Assistant uses `knowledge.json`. Decide whether you are comfortable with that; remove `Techers.txt` from the public repo if it is not needed online.
- **AI Assistant on GitHub Pages:** it calls `/api/chat`, which only exists when you run `server.js` locally. On GitHub Pages it falls back to the school knowledge file (existing behaviour, unchanged).
- **Firebase web config** (apiKey etc.) is meant to be public; protection comes from `FireStore.rules`, which are unchanged. Anonymous visitors can still read/write several collections (see your README); tightening this needs per-user accounts.
- Private pages (Attendance, Schedule, Teacher/Student Management, Backup, AI admin) now carry `noindex, nofollow`. `robots.txt` deliberately does not block them so search engines can read the noindex tag.
- `robots.txt` and `sitemap.xml` are only honoured by crawlers at a domain root. On `github.io/Portal/` submit the sitemap URL directly in Google Search Console.
- Hub JavaScript only toggles visibility of pre-rendered articles; no user input is written into the page, so there is no injected-HTML path.
