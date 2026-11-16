"""Render papers.html from accepted.json. Random split with a fixed seed so reruns are stable."""
import json, random, sys, html
src, site = sys.argv[1], sys.argv[2]
SPOTLIGHTS = {51, 149, 187, 247}
papers = [p for p in json.load(open(src, encoding="utf-8")) if not p["venueid"].endswith("Withdrawn_Submission")]
nums = {p["number"] for p in papers}
missing = SPOTLIGHTS - nums
assert not missing, f"spotlights not in accepted list: {missing}"

rng = random.Random(2026)
spot = [p for p in papers if p["number"] in SPOTLIGHTS]
rest = [p for p in papers if p["number"] not in SPOTLIGHTS]
rng.shuffle(spot); rng.shuffle(rest)
half = (len(rest) + 1) // 2
sessions = [
    ("Poster session 1", "11:00–12:00", spot[:2], sorted(rest[:half], key=lambda p: p["title"].lower())),
    ("Poster session 2", "14:30–15:30", spot[2:], sorted(rest[half:], key=lambda p: p["title"].lower())),
]
e = lambda s: html.escape(s, quote=True)

def item(p, spotlight):
    tag = '<span class="paper-tag">Spotlight</span>' if spotlight else ""
    cls = ' class="paper-spotlight"' if spotlight else ""
    return (f'          <li{cls}><div><h3>{e(p["title"])}</h3>'
            f'<p>{e(", ".join(a["fullname"].strip() if isinstance(a, dict) else a for a in p["authors"]))}</p></div>{tag}</li>')

blocks = []
for i, (name, time, sp, others) in enumerate(sessions, 1):
    count = len(sp) + len(others)
    items = "\n".join([item(p, True) for p in sp] + [item(p, False) for p in others])
    blocks.append(f'''    <section class="section{' section-alt' if i == 2 else ''}" id="session-{i}"><div class="container">
      <div class="section-heading"><div><p class="section-kicker">Session {i:02d} · {time}</p><h2>{name}</h2></div><p>{count} posters, with spotlight papers listed first.</p></div>
      <ol class="paper-list">
{items}
      </ol>
    </div></section>''')

tpl = open(f"{site}/about.html", encoding="utf-8").read()
head, _, _ = tpl.partition("  <main id=\"main\">")
_, _, foot = tpl.partition("  </main>\n")
head = head.replace("About the NeurIPS 2026 Workshop on Interpretability for Discovery.",
                    "Accepted papers presented at the NeurIPS 2026 Workshop on Interpretability for Discovery.")
head = head.replace("<title>About: Interpretability for Discovery</title>", "<title>Presented Papers: Interpretability for Discovery</title>")
head = head.replace('<a aria-current="page" href="about.html">About</a>', '<a href="about.html">About</a>')
head = head.replace('<nav class="nav-links" aria-label="Primary navigation"><a href="index.html">Home</a><a href="about.html">About</a><a href="papers.html">',
                    '<nav class="nav-links" aria-label="Primary navigation"><a href="index.html">Home</a><a href="about.html">About</a><a aria-current="page" href="papers.html">')
main = f'''  <main id="main">
    <header class="page-hero"><div class="container"><p class="eyebrow">NeurIPS 2026 Workshop</p><h1>Presented <span class="accent">Papers</span></h1><p>{len(papers)} accepted papers will be presented across two poster sessions. Spotlight papers are also presented as short talks.</p>
      <div class="session-jump"><a class="button button-secondary" href="#session-1">Session 1 · {sessions[0][1]} ↓</a><a class="button button-secondary" href="#session-2">Session 2 · {sessions[1][1]} ↓</a></div></div></header>

{chr(10).join(blocks)}
  </main>
'''
open(f"{site}/papers.html", "w", encoding="utf-8").write(head + main + foot)
print("rendered", len(papers), "papers:", [len(s[2]) + len(s[3]) for s in sessions])
