# Morning Cut site

This repo is the public page for Morning Cut, a personal tool that builds one person's daily news email from the newsletters in their Gmail inbox. The site gives the tool a public home page and a privacy policy. The tool's own code lives elsewhere.

## Layout

| File | Job |
|---|---|
| `index.html` | The home page. It says what Morning Cut is and links to the privacy policy. |
| `privacy.html` | The privacy policy, including the Google API Services User Data Policy statement. |
| `style.css` | The one stylesheet, 8 lines. |

The site is three static files with no build step, no JavaScript and no dependencies. Open `index.html` in a browser to preview a change.

## Hosting

GitHub Pages serves the root of `main` at https://jbrowning24.github.io/morning-cut/. The repo is public. A push to `main` is a publish.

The local folder is `morning-cut-site` and the GitHub repo is `jbrowning24/morning-cut`.

## Rules

- Every word on this site is public and describes how the tool handles Gmail data. A change to `privacy.html` must match what the tool does. Confirm the behavior with the owner before changing a claim.
- Keep the two URLs stable. The policy carries Google's API Services User Data Policy statement, which a Google OAuth app requires, so treat the home page and `privacy.html` as linked from that app's consent screen. Renaming either file breaks those links.
- Keep links relative (`style.css`, `privacy.html`), because Pages serves the site under the `/morning-cut/` path.
- Keep the site plain. Add no scripts, trackers, fonts or frameworks.

Read [GOALS.md](GOALS.md) before a scheduled or loop run. It holds this repo's goal, budget and stop condition.
