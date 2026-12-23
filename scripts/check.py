"""Checks the site against the rules in CLAUDE.md.

    python3 scripts/check.py

Standard library only. Prints one line per problem and exits 1 if any exist.
"""
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = ["index.html", "privacy.html"]  # the two URLs that must stay stable
POLICY_NAME = "Google API Services User Data Policy"
POLICY_URL = "https://developers.google.com/terms/api-services-user-data-policy"
# "Add no scripts, trackers, fonts or frameworks."
BANNED = {"script", "iframe", "object", "embed", "img", "video", "audio"}


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags, self.refs, self.text = [], [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.tags.append((tag, a, self.getpos()[0]))
        for key in ("href", "src"):
            if a.get(key):
                self.refs.append((tag, a[key], self.getpos()[0]))

    def handle_data(self, data):
        self.text.append(data)


def main():
    problems = []
    for name in PAGES + ["style.css"]:
        if not (ROOT / name).is_file():
            problems.append(f"{name} is missing, and its URL must stay stable")
    pages = {}
    for name in PAGES:
        path = ROOT / name
        if not path.is_file():
            continue
        page = Page()
        page.feed(path.read_text(encoding="utf-8"))
        pages[name] = page
        for tag, attrs, line in page.tags:
            if tag in BANNED:
                problems.append(f"{name}:{line} has a <{tag}>, and the site "
                                f"stays plain")
            if tag == "style" or "style" in attrs:
                problems.append(f"{name}:{line} has inline CSS, and style.css "
                                f"is the one stylesheet")
            if any(k.startswith("on") for k in attrs):
                problems.append(f"{name}:{line} has an inline event handler")
        for tag, ref, line in page.refs:
            external = ref.startswith(("http:", "https:", "//"))
            if tag != "a" and external:
                problems.append(f"{name}:{line} loads {ref} from another "
                                f"site")
            elif ref.startswith("http:"):
                problems.append(f"{name}:{line} links to {ref} without https")
            elif not external and not ref.startswith(("mailto:", "#")):
                if ref.startswith("/"):
                    problems.append(f"{name}:{line} links to {ref}, and links "
                                    f"stay relative under /morning-cut/")
                elif not (ROOT / ref.split("#")[0].split("?")[0]).is_file():
                    problems.append(f"{name}:{line} links to {ref}, which "
                                    f"does not exist")
    def links(name):
        return {r for t, r, _ in pages[name].refs} if name in pages else set()
    if "index.html" in pages and "privacy.html" not in links("index.html"):
        problems.append("index.html does not link to privacy.html")
    if "privacy.html" in pages:
        text = " ".join(" ".join(pages["privacy.html"].text).split())
        if POLICY_NAME not in text or "Limited Use" not in text:
            problems.append("privacy.html lost the Google API Services User "
                            "Data Policy statement with Limited Use")
        if POLICY_URL not in links("privacy.html"):
            problems.append(f"privacy.html does not link to {POLICY_URL}")
    for p in problems:
        print(p)
    print(f"{len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
