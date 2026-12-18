#!/usr/bin/env python3
"""Build assets/github*.svg from the GitHub GraphQL API.

With GITHUB_TOKEN set, it draws real public data. Without it, it draws a
"waiting for first sync" panel and never invents numbers. If the API fails,
it exits with an error and leaves the last good panel untouched.
"""
import json
import os
import sys
import urllib.request
from datetime import datetime, timezone

from nexus import (CYAN, DESKTOP, DIM, LILAC, LINE, MOBILE, PINK, VIOLET, WHITE, box, margin, save,
                   section, text, top)

LOGIN = os.environ.get("PROFILE_LOGIN", "atticoth")
QUERY = """query($login:String!,$after:String){user(login:$login){
 followers{totalCount} pullRequests{totalCount} issues{totalCount}
 contributionsCollection{totalCommitContributions contributionCalendar{totalContributions
  weeks{contributionDays{date contributionCount}}}}
 repositories(first:100,after:$after,ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC){
  totalCount pageInfo{hasNextPage endCursor}
  nodes{stargazerCount languages(first:20,orderBy:{field:SIZE,direction:DESC}){edges{size node{name}}}}}}}"""


def fetch(token):
    after, repos, user = None, [], None
    while True:
        req = urllib.request.Request(
            "https://api.github.com/graphql",
            json.dumps({"query": QUERY, "variables": {"login": LOGIN, "after": after}}).encode(),
            {"Authorization": f"Bearer {token}", "Content-Type": "application/json",
             "User-Agent": "attico-nexus"})
        with urllib.request.urlopen(req, timeout=30) as res:
            data = json.load(res)
        if data.get("errors") or not (data.get("data") or {}).get("user"):
            sys.exit(f"GitHub API error: {data.get('errors')}")
        page = data["data"]["user"]
        user = user or page
        repos += page["repositories"]["nodes"]
        info = page["repositories"]["pageInfo"]
        if not info["hasNextPage"]:
            break
        after = info["endCursor"]
    langs = {}
    for repo in repos:
        for edge in repo["languages"]["edges"]:
            langs[edge["node"]["name"]] = langs.get(edge["node"]["name"], 0) + edge["size"]
    total = sum(langs.values())
    cal = user["contributionsCollection"]
    return {
        "stats": [("Contributions (1 year)", cal["contributionCalendar"]["totalContributions"]),
                  ("Commits (1 year)", cal["totalCommitContributions"]),
                  ("Pull requests", user["pullRequests"]["totalCount"]),
                  ("Public repositories", user["repositories"]["totalCount"]),
                  ("Stars received", sum(r["stargazerCount"] for r in repos))],
        "langs": [(n, s / total) for n, s in sorted(langs.items(), key=lambda kv: -kv[1])[:5]],
        "weeks": [(w["contributionDays"][0]["date"], sum(d["contributionCount"] for d in w["contributionDays"]))
                  for w in cal["contributionCalendar"]["weeks"]],
        "synced": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
    }


def render(W, data):
    wide, m, y0 = W == DESKTOP, margin(W), top(W)
    b = section(W, "05", "GITHUB INTELLIGENCE")
    if not data:
        b += box(m, y0, W - 2 * m, 64) + f'<rect class="led" x="{m + 18}" y="{y0 + 27}" width="10" height="10" fill="{LILAC}"/>'
        b += text(m + 42, y0 + 37, "Waiting for first data sync", 16, DIM)
        return save("github", W, y0 + 92, "05 GitHub intelligence. Waiting for the first data sync.", b)
    gap, inner = 14, W - 2 * m
    if wide:  # three cards in one row
        w, h, ah, pad, fs, head = (inner - 2 * gap) / 3, 178, 178, 14, 14, 15
        (sx, sy), (lx, ly), (ax, ay) = [(m + i * (w + gap), y0) for i in range(3)]
    else:
        w, h, ah, pad, fs, head = inner, 226, 214, 18, 16, 16
        (sx, sy), (lx, ly), (ax, ay) = [(m, y0 + i * (h + gap)) for i in range(3)]
    first, step = (56, 26) if wide else (68, 33)
    for x, y, ch, title in ((sx, sy, h, "STATS"), (lx, ly, h, "TOP LANGUAGES"), (ax, ay, ah, "ACTIVITY")):
        b += box(x, y, w, ch) + text(x + pad, y + (26 if wide else 32), title, head, CYAN, True)
    for i, (name, value) in enumerate(data["stats"]):
        yy = sy + first + i * step
        b += text(sx + pad, yy, name, fs, "#B6C2D2") + text(sx + w - pad, yy, f"{value:,}", fs, WHITE, True, "end")
    if not data["langs"]:
        b += text(lx + pad, ly + first, "No public language data", fs, DIM)
    bar = w - 2 * pad
    for i, (name, share) in enumerate(data["langs"]):
        yy = ly + (50 if wide else 60) + i * (27 if wide else 34)
        color = (CYAN, LILAC, VIOLET, PINK, DIM)[i]
        b += text(lx + pad, yy, name[:20], fs - 1, "#B6C2D2") + text(lx + w - pad, yy, f"{share:.1%}", fs - 1, WHITE, True, "end")
        b += f'<path d="M{lx + pad:.1f} {yy + 7}h{bar:.1f}" stroke="{LINE}" stroke-width="3"/><path d="M{lx + pad:.1f} {yy + 7}h{max(bar * share, 2):.1f}" stroke="{color}" stroke-width="3"/>'
    # weekly activity
    x0, x1, hi, base = ax + pad, ax + w - pad, ay + (48 if wide else 66), ay + ah - (32 if wide else 42)
    b += "".join(f'<path d="M{x0:.1f} {gy:.0f}H{x1:.1f}" stroke="{LINE}" stroke-dasharray="2 6"/>' for gy in (hi, (hi + base) / 2))
    weeks = data["weeks"] if wide else data["weeks"][-26:]
    peak = max((v for _, v in weeks), default=0)
    gapx = (x1 - x0) / max(len(weeks) - 1, 1)
    pts = [(x0 + i * gapx, base - (base - hi) * v / max(peak, 1)) for i, (_, v) in enumerate(weeks)]
    line = "L".join(f"{px:.1f} {py:.1f}" for px, py in pts)
    b += f'<defs><linearGradient id="area" x2="0" y2="1"><stop stop-color="{VIOLET}" stop-opacity=".55"/><stop offset="1" stop-color="{VIOLET}" stop-opacity=".04"/></linearGradient></defs>'
    b += f'<path d="M{x0:.1f} {base}L{line}L{x1:.1f} {base}Z" fill="url(#area)"/><path d="M{line}" fill="none" stroke="{CYAN}" stroke-width="2" stroke-linejoin="round"/>'
    b += text(x1, ay + (26 if wide else 32), f"peak {peak}/week", fs - 2, DIM, anchor="end")
    last, free = "", x0
    for (date, _), (px, _) in zip(weeks, pts):
        month = datetime.strptime(date, "%Y-%m-%d").strftime("%b")
        if month != last and px >= free and px + 26 <= x1:
            b += text(px, base + 20, month, 13, DIM)
            free = px + 48
        last = month
    end = ay + ah
    b += text(W - m, end + 20, f"Public data, synced {data['synced']}", 12 if wide else 14, DIM, anchor="end")
    label = ("05 GitHub intelligence. " + ", ".join(f"{n}: {v}" for n, v in data["stats"]) + ". Top languages: "
             + ", ".join(f"{n} {s:.1%}" for n, s in data["langs"]) + ".")
    save("github", W, end + (34 if wide else 44), label, b)


if __name__ == "__main__":
    token = os.environ.get("GITHUB_TOKEN")
    result = fetch(token) if token else None
    for width in (DESKTOP, MOBILE):
        render(width, result)
    print("GitHub panel updated" if result else "No GITHUB_TOKEN: placeholder panel written")
