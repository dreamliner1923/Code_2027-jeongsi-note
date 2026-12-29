#!/usr/bin/env python3
"""dialogue.txt + template.html -> ../index.html (Claude Code 작성, 결정론적 빌드)"""
import html, pathlib, re

here = pathlib.Path(__file__).resolve().parent
lines = (here / "dialogue.txt").read_text(encoding="utf-8").splitlines()
who = {"C": ("컨설턴트", "c"), "F": ("가족", "f"), "S": ("학생", "f")}

parts, cur = [], None
for ln in lines:
    if not ln.strip():
        continue
    if ln.startswith("## "):
        cur = {"title": ln[3:].strip(), "rows": []}
        parts.append(cur)
        continue
    k, t = ln.split("|", 1)
    cur["rows"].append((k, t))

out = []
for i, p in enumerate(parts):
    rows = []
    prev = None
    for k, t in p["rows"]:
        t = html.escape(t)
        if k == "N":
            rows.append(f'<p class="note">{t}</p>')
            prev = None
            continue
        name, cls = who[k]
        tag = "" if prev == k else f'<span class="who">{name}</span>'
        rows.append(f'<div class="msg {cls}">{tag}<p>{t}</p></div>')
        prev = k
    out.append(
        f'<details class="part"{" open" if i == 0 else ""}><summary>{html.escape(p["title"])}'
        f'<span class="cnt">{len(p["rows"])}</span></summary><div class="chat">{"".join(rows)}</div></details>'
    )

tpl = (here / "template.html").read_text(encoding="utf-8")
(here.parent / "index.html").write_text(tpl.replace("<!--DIALOGUE-->", "\n".join(out)), encoding="utf-8")
print(f"{len(parts)} parts, {sum(len(p['rows']) for p in parts)} lines")
