# French Daily — A1

A zero-knowledge French course for English speakers, with 17 ordered units, 714 vocabulary entries (words, forms and useful phrases), 85 grammar questions and 17 short dialogues. Standard French, with a few Swiss French variants. The last unit introduces basic past tense. Level labels are approximate, not a certified CEFR curriculum.

## Install on an iPhone using GitHub Pages (free)
1. Create a NEW public repository called `french-daily` at https://github.com/new. Do not overwrite the Deutsch Daily repository.
2. Unzip the project. Upload the files directly into the repository root (index.html, app.js, data.js, style.css, manifest.webmanifest, sw.js, both PNG icons, and optionally the README, CSV and editable course source). Do not upload the ZIP as the app or nest everything in another folder. Commit changes.
3. In your repository, Settings → Pages → Build and deployment: Deploy from a branch → main → / (root) → Save.
4. Once the deployment succeeds, open Settings → Pages again and use Visit site. Your URL normally looks like `https://YOUR-USERNAME.github.io/french-daily/`. You can also check Actions → pages build and deployment.
5. Send the URL to your husband. On his iPhone, open in Safari → Share → Add to Home Screen (enable Open as Web App if shown) → Add. Open the app online first so the service worker caches the files. App content works offline after caching; speech synthesis depends on device voices and may need connectivity.

## Test on a Mac
Run `python3 -m http.server 8000` from the folder containing index.html, then open http://localhost:8000. No packages or API keys required.

## Learning
Start with unit 1. Read and listen to the first lesson, do flashcards, complete the grammar checkpoint, and practise the conversation. Daily practice mixes vocabulary up to the recommended unit. Reviews use simple spaced intervals of 1, 3, 7, 14 and 30 days; mistakes are due immediately. Grammar checkpoints are passed with at least four correct answers out of five. A unit is considered ready to move on from after passing its checkpoint and practising at least 12 of its entries; this is a study suggestion, not proof of mastery. Type answers with accents; the app accepts missing accents and points out the correct spelling. Some valid translations differ from the model answer. Listening uses the browser's available French speech synthesis, preferring fr-CH if present.

## Data and editing
All progress lives locally in the browser (no account, analytics or server database). Use Progress → Export/Import to back up or transfer progress. The German app uses a different storage key and repository. Public repository means source and course content are public, not progress. iOS may clear website storage, so export regularly. To edit the course, modify course.txt and build.py, then run `python3 build.py` to regenerate data.js and vocabulary.csv. IDs are sequential: append new entries instead of reordering existing ones if preserving progress is important. For a new published version, bump CACHE in sw.js and commit the changed files. The standalone preview is for trying the app on a browser; use the complete project for installation.
