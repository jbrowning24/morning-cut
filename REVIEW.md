# Review instructions

Failure in this repo means `privacy.html` states something the tool doesn't do or leaves out something it does, a page's address changes, or the site gains a script, a tracker or an outside font. That's always Important. The policy is public, and a Google OAuth consent screen links to it.

- A claim about the tool's behavior needs evidence from the tool's repo, `jbrowning24/newsletter-digest`. Its `CLAUDE.md` says where the pipeline runs, which Google scopes it asks for, where its files live and which services receive text. Name the file and the line.
- When `privacy.html` changes, check every sentence of the policy against that repo, including the sentences the change left alone.
- When the tool gains a scope, a place it stores data or a service it sends text to, the policy has to say so in the same change or the one before it.
- The Google API Services User Data Policy statement and its link stay word for word.
- Skip anything `scripts/check.py` already checks, which is the two file names, relative links, banned tags and the policy statement's presence.
- Wording and style are a Nit. Report five of those at most.
