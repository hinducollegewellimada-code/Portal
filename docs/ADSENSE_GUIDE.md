# Google AdSense guide

No ad code runs until you turn it on. No approval is guaranteed: Google reviews every site manually.

## Where to put your publisher ID
Open `assets/js/adsense-config.js` and edit **one place**:
```js
enabled: true,
publisherId: "ca-pub-1234567890123456",   // your real ID from AdSense > Account > Settings
```
The loader (`assets/js/ads.js`) then adds Google's script and the `google-adsense-account` meta tag on public pages only. Admin and portal pages never load it.

## Ad slots (optional)
In AdSense: *Ads → By ad unit → Display ads*, create responsive units, copy each numeric `data-ad-slot` ID into `slots` in the config. Slot names: `article-top`, `article-middle`, `article-bottom`, `listing`, `sidebar`. Empty slots stay invisible. For Auto ads only, set `autoAds: true` and manage placement in AdSense.

## Verification steps
1. Create/sign in to your AdSense account and add the site URL.
2. Publish the config change, then choose the "Ads code snippet" or "Meta tag" verification and click Verify. If verification fails because the crawler does not run JavaScript, paste the snippet Google gives you directly inside `<head>` of `index.html` (and other public pages) instead.
3. Wait for review (days to weeks). Do not click your own ads.

## Before you apply (checklist)
- [ ] Real contact details in `contact.html` and `about.html` (remove all highlighted placeholders).
- [ ] A teacher or admin reads the 14 articles and corrects anything; add real named authors if you want.
- [ ] Add more original articles over time. Aim for 30+ before applying; thin sites are often rejected for "low value content".
- [ ] Consider a **custom domain** (e.g. `hinducollegewellimada.lk`). AdSense generally needs a domain/site you own and control; a `github.io` project address is a common cause of rejection and also prevents a root `ads.txt`.
- [ ] If visitors from the EU/UK/Switzerland are expected, use a Google-certified consent tool (CMP).
- [ ] Do not place ads on or near login, admin or student-data pages (this package does not).

## ads.txt
Google may ask for an `ads.txt` at the **root of your domain** (`https://yourdomain/ads.txt`). A project site under `github.io/Portal/` cannot serve a root file, which is another reason to use a custom domain. After AdSense approves you it shows the exact line, which looks like:
```
google.com, pub-XXXXXXXXXXXXXXXX, DIRECT, f08c47fec0942fa0
```
Replace the X's with your own publisher number (digits only, no `ca-`), save as `ads.txt` in the repo root, publish, and check it opens at your domain root. Do not add the file with a fake ID.
