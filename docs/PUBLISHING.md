# Publishing the updated website (GitHub Pages)

1. **FIRST: revoke the old Groq key.** The original `Ai Assitant/.env.example` contained what looks like a real Groq API key (`gsk_...`). Anything uploaded to a public repo must be treated as stolen. Log in to console.groq.com, delete that key and create a new one. The new `.env.example` only has a placeholder. Never put real keys in files you upload.
2. Unzip `Portal-upgraded.zip`.
3. Open your GitHub repo `Portal`. Delete the old `Thubnail` folder (the new images are in `assets/img`). Then upload/replace everything from the unzipped folder (GitHub: *Add file → Upload files*, drag all files and folders, commit). Keep the folder name `Ai Assitant` unchanged.
4. Repo *Settings → Pages*: source = your branch, folder `/ (root)`. Wait 1–2 minutes.
5. Open https://hinducollegewellimada-code.github.io/Portal/ and click through: Home, Knowledge Hub, an article, About, Contact, Privacy, and each school service (log in as before).
6. Firebase is untouched: same config, same `FireStore.rules`, same login flow. Do not change your Firestore rules.

## Editing or adding articles
Articles live in `tools/articles.py`. After editing run `python3 tools/build.py` then `python3 tools/qa.py`, and upload the changed files. (No Python? Ask for help, or edit the generated HTML files directly.)

## Replace placeholders
Search all files for `[` inside `<mark>` tags (`contact.html`, `about.html`) and replace with real, verified school details.
