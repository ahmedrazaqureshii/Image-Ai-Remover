#!/usr/bin/env python3
"""Apply Decap content title and meta description edits to the HTML pages.

Decap edits content/guides/*.md and content/pages/*.md. The live pages are
static HTML, so after a Decap save, run this script and push again, or ask
Muse to rebuild. It syncs title and meta description only. Body text and
FAQ edits in Decap are saved in the content files and need a page rebuild
before visitors see them. Tool JavaScript is never touched by this script.
Needs PyYAML: pip install pyyaml
"""
import html, pathlib, re, sys
try:
    import yaml
except ImportError:
    sys.exit("PyYAML is needed: pip install pyyaml")

ROOT = pathlib.Path(__file__).resolve().parent.parent
changed = 0
for md in sorted((ROOT / "content").rglob("*.md")):
    text = md.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        print("skip, no frontmatter:", md.name); continue
    fm = yaml.safe_load(m.group(1)) or {}
    path = fm.get("path") or "/"
    page = ROOT / "index.html" if path == "/" else ROOT / path.strip("/") / "index.html"
    if not page.exists():
        print("skip, page not found for", md.name, path); continue
    doc = page.read_text(encoding="utf-8")
    title = html.escape(str(fm.get("title", "")), quote=True)
    desc = html.escape(str(fm.get("description", "")), quote=True)
    new = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", doc, count=1, flags=re.S)
    new = re.sub(r'(<meta name="description" content=")[^"]*(")', rf"\g<1>{desc}\g<2>", new, count=1)
    new = re.sub(r'(<meta property="og:title" content=")[^"]*(")', rf"\g<1>{title}\g<2>", new, count=1)
    new = re.sub(r'(<meta property="og:description" content=")[^"]*(")', rf"\g<1>{desc}\g<2>", new, count=1)
    new = re.sub(r'(<meta name="twitter:title" content=")[^"]*(")', rf"\g<1>{title}\g<2>", new, count=1)
    new = re.sub(r'(<meta name="twitter:description" content=")[^"]*(")', rf"\g<1>{desc}\g<2>", new, count=1)
    if new != doc:
        page.write_text(new, encoding="utf-8")
        changed += 1
        print("updated title/meta:", path)
print("done,", changed, "page(s) updated. Body and FAQ edits still need a rebuild.")
