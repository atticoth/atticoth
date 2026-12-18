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
                   section, text)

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
    wide, m = W == DESKTOP, margin(W)
    b = section(W, "05", "GITHUB INTELLIGENCE")
    if not data:
        b += box(m, 84, W - 2 * m, 64) + f'<rect class="led" x="{m + 18}" y="111" width="10" height="10" fill="{LILAC}"/>'
        b += text(m + 42, 121, "Waiting for first data sync", 16, DIM)
        return save("github", W, 176, "05 GitHub intelligence. Waiting for the first data sync.", b)
    gap = 14
    w = (W - 2 * m - gap) / 2 if wide else W - 2 * m
    card_h = 226
    cards = [(m, 84), (m + w + gap, 84) if wide else (m, 84 + card_h + gap)]
    for (x, y), title in zip(cards, ("STATS", "TOP LANGUAGES")):
        b += box(x, y, w, card_h) + text(x + 18, y + 32, title, 16, CYAN, True)
    (sx, sy), (lx, ly) = cards
    for i, (name, value) in enumerate(data["stats"]):
        yy = sy + 68 + i * 33
        b += text(sx + 18, yy, name, 16, "#B6C2D2") + text(sx + w - 18, yy, f"{value:,}", 17, WHITE, True, "end")
    if not data["langs"]:
        b += text(lx + 18, ly + 68, "No public language data", 16, DIM)
    bar = w - 36
    for i, (name, share) in enumerate(data["langs"]):
        yy = ly + 60 + i * 34
        color = (CYAN, LILAC, VIOLET, PINK, DIM)[i]
        b += text(lx + 18, yy, name[:24], 15, "#B6C2D2") + text(lx + w - 18, yy, f"{share:.1%}", 15, WHITE, True, "end")
        b += f'<path d="M{lx + 18:.1f} {yy + 9}h{bar:.1f}" stroke="{LINE}" stroke-width="4"/><path d="M{lx + 18:.1f} {yy + 9}h{max(bar * share, 2):.1f}" stroke="{color}" stroke-width="4"/>'
    # weekly activity
    y = cards[1][1] + card_h + gap
    full, ah = W - 2 * m, 214
    b += box(m, y, full, ah) + text(m + 18, y + 32, "CONTRIBUTION ACTIVITY", 16, CYAN, True)
    x0, x1, top, base = m + 18, W - m - 18, y + 66, y + ah - 42
    b += "".join(f'<path d="M{x0} {gy:.0f}H{x1}" stroke="{LINE}" stroke-dasharray="2 6"/>' for gy in (top, (top + base) / 2))
    b += f'<path d="M{x0} {base}H{x1}" stroke="{LINE}" stroke-width="1.5"/>'
    weeks = data["weeks"] if wide else data["weeks"][-26:]
    peak = max(v for _, v in weeks)
    step = (x1 - x0) / max(len(weeks) - 1, 1)
    pts = [(x0 + i * step, base - (base - top) * v / max(peak, 1)) for i, (_, v) in enumerate(weeks)]
    line = "L".join(f"{px:.1f} {py:.1f}" for px, py in pts)
    b += f'<defs><linearGradient id="area" x2="0" y2="1"><stop stop-color="{VIOLET}" stop-opacity=".55"/><stop offset="1" stop-color="{VIOLET}" stop-opacity=".04"/></linearGradient></defs>'
    b += f'<path d="M{x0} {base}L{line}L{x1} {base}Z" fill="url(#area)"/><path d="M{line}" fill="none" stroke="{CYAN}" stroke-width="2" stroke-linejoin="round"/>'
    b += text(x1, y + 32, f"peak {peak}/week", 14, DIM, anchor="end")
    last, free = "", x0
    for (date, _), (px, _) in zip(weeks, pts):
        month = datetime.strptime(date, "%Y-%m-%d").strftime("%b")
        if month != last and px >= free and px + 26 <= x1:
            b += text(px, base + 24, month, 14, DIM)
            free = px + 50
        last = month
    b += text(W - m, y + ah + 26, f"Public data, synced {data['synced']}", 14, DIM, anchor="end")
    label = ("05 GitHub intelligence. " + ", ".join(f"{n}: {v}" for n, v in data["stats"]) + ". Top languages: "
             + ", ".join(f"{n} {s:.1%}" for n, s in data["langs"]) + ".")
    save("github", W, y + ah + 44, label, b)


if __name__ == "__main__":
    token = os.environ.get("GITHUB_TOKEN")
    result = fetch(token) if token else None
    for width in (DESKTOP, MOBILE):
        render(width, result)
    print("GitHub panel updated" if result else "No GITHUB_TOKEN: placeholder panel written")
