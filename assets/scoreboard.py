#!/usr/bin/env python3
"""
PRIYANSHU.EXE — live pixel scoreboard
=====================================
Pulls your real GitHub numbers through the GraphQL API and draws them as an
arcade high-score screen → assets/scoreboard.svg

Runs automatically from .github/workflows/scoreboard.yml.
Local preview with fake numbers:  python3 assets/scoreboard.py --demo
"""
import datetime as dt
import json
import os
import random
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_assets import (  # noqa: E402  (shared pixel font + helpers)
    BG, INK, DEEP, MAG, CYAN, YEL, PUR, WHITE, DIM, SLOT, COMMON_CSS, SCAN_DEFS,
    f, tw, ptext, svg_wrap, frame, scanlines, roll_css, write,
)

QUERY = """
query($login: String!) {
  user(login: $login) {
    login
    followers { totalCount }
    pullRequests { totalCount }
    issues { totalCount }
    repositories(ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC, first: 100) {
      totalCount
      nodes {
        name
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name color } }
        }
      }
    }
    contributionsCollection {
      totalCommitContributions
      restrictedContributionsCount
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""


def fetch(login, token):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json",
                 "User-Agent": "pridev07-scoreboard"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        payload = json.load(r)
    if payload.get("errors") or not (payload.get("data") or {}).get("user"):
        sys.exit(f"GitHub API error: {payload.get('errors')}")
    return payload["data"]["user"]


def parse(user):
    login = user["login"]
    repos = [r for r in user["repositories"]["nodes"] if r["name"].lower() != login.lower()]
    langs = {}
    for r in repos:
        for e in r["languages"]["edges"]:
            n = e["node"]["name"]
            langs.setdefault(n, [0, e["node"]["color"] or PUR])[0] += e["size"]
    total = sum(v[0] for v in langs.values()) or 1
    top = sorted(langs.items(), key=lambda kv: -kv[1][0])[:6]
    cc = user["contributionsCollection"]
    days = sorted((d for w in cc["contributionCalendar"]["weeks"] for d in w["contributionDays"]),
                  key=lambda d: d["date"])
    return {
        "login": login.upper(),
        "rows": [
            ("CONTRIBUTIONS", cc["contributionCalendar"]["totalContributions"]),
            ("COMMITS", cc["totalCommitContributions"] + cc["restrictedContributionsCount"]),
            ("PULL REQUESTS", user["pullRequests"]["totalCount"]),
            ("ISSUES", user["issues"]["totalCount"]),
            ("STARS EARNED", sum(r["stargazerCount"] for r in repos)),
            ("REPOS", user["repositories"]["totalCount"]),
            ("FOLLOWERS", user["followers"]["totalCount"]),
        ],
        "langs": [(n, v[0] / total, v[1]) for n, v in top],
        "days": [d["contributionCount"] for d in days[-30:]],
    }


def demo():
    rnd = random.Random(1)
    return {
        "login": "PRIDEV07",
        "rows": [("CONTRIBUTIONS", 612), ("COMMITS", 488), ("PULL REQUESTS", 23), ("ISSUES", 9),
                 ("STARS EARNED", 41), ("REPOS", 37), ("FOLLOWERS", 58)],
        "langs": [("JavaScript", .34, "#f1e05a"), ("Dart", .22, "#00B4AB"), ("Python", .16, "#3572A5"),
                  ("C++", .12, "#f34b7d"), ("PHP", .09, "#4F5D95"), ("CSS", .07, "#663399")],
        "days": [rnd.choice([0, 0, 1, 2, 3, 5, 8, 12]) for _ in range(30)],
    }


def render(s):
    W, H = 960, 548
    css = [COMMON_CSS, roll_css(H, 8),
           ".row{animation:rowin .35s both}@keyframes rowin{from{opacity:0;transform:translateX(-24px)}to{opacity:1;transform:none}}",
           ".seg{transform-box:fill-box;transform-origin:left center;animation:segin .25s both}"
           "@keyframes segin{from{opacity:0;transform:scaleX(.1)}to{opacity:1;transform:none}}",
           ".blk{transform-box:fill-box;transform-origin:center bottom;animation:blk .22s both}"
           "@keyframes blk{from{opacity:0;transform:scaleY(.1)}to{opacity:1;transform:none}}"]
    defs = [SCAN_DEFS, f'<clipPath id="fr"><rect width="{W}" height="{H}" rx="18"/></clipPath>',
            '<pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse">'
            f'<rect x="11" y="11" width="2" height="2" fill="{SLOT}"/></pattern>']
    b = [f'<g clip-path="url(#fr)">',
         f'<rect width="{W}" height="{H}" fill="{BG}"/><rect width="{W}" height="{H}" fill="url(#dots)"/>',
         f'<rect width="{W}" height="64" fill="{DEEP}"/><rect y="62" width="{W}" height="3" fill="{MAG}"/>',
         ptext("HIGH SCORES", 480, 22, 4, YEL, "middle"),
         ptext("PLAYER", 36, 18, 2, DIM), ptext(s["login"], 36, 36, 2, CYAN),
         ptext("UPDATED", 924, 18, 2, DIM, "end"),
         ptext(dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d"), 924, 36, 2, CYAN, "end")]

    # ── left: player record
    b.append(ptext("PLAYER RECORD · LAST 12 MONTHS", 36, 86, 2, MAG))
    ranks = ["1ST", "2ND", "3RD", "4TH", "5TH", "6TH", "7TH"]
    rcol = [YEL, CYAN, MAG, WHITE, YEL, CYAN, MAG]
    y = 112
    for i, (label, val) in enumerate(s["rows"]):
        digits = f"{min(val, 999999):06d}"
        lead = len(digits) - len(digits.lstrip("0")) if val else 5
        vx = 470 - tw(digits, 3)
        dots = "".join(f'<rect x="{x}" y="{y + 16}" width="3" height="3" fill="{SLOT}"/>'
                       for x in range(int(100 + tw(label, 3) + 10), int(vx - 8), 9))
        b.append(f'<g class="row" style="animation-delay:{.2 + i * .12:.2f}s">'
                 f'{ptext(ranks[i], 36, y, 3, rcol[i])}{ptext(label, 100, y, 3, WHITE)}{dots}'
                 f'{ptext(digits[:lead], vx, y, 3, SLOT) if lead else ""}'
                 f'{ptext(digits[lead:], vx + lead * 18, y, 3, YEL)}</g>')
        y += 34

    # ── right: weapon mastery (languages)
    b.append(f'<rect x="494" y="84" width="2" height="250" fill="{SLOT}"/>')
    b.append(ptext("WEAPON MASTERY", 520, 86, 2, MAG))
    y = 114
    for i, (name, share, color) in enumerate(s["langs"]):
        label = name.upper()[:10]
        b.append(ptext(label, 520, y + 2, 2, WHITE))
        n = max(1, round(share * 15)) if share > 0 else 0
        for k in range(15):
            b.append(f'<rect x="{648 + k * 15}" y="{y}" width="12" height="18" fill="{SLOT}"/>')
        for k in range(n):
            b.append(f'<rect class="seg" x="{648 + k * 15}" y="{y}" width="12" height="18" fill="{color}" '
                     f'style="animation-delay:{.4 + i * .15 + k * .03:.2f}s"/>')
        b.append(ptext(f"{share * 100:.0f}%", 924, y + 2, 2, YEL, "end"))
        y += 36
    if not s["langs"]:
        b.append(ptext("NO DATA YET", 520, 120, 2, DIM))

    # ── bottom: XP per day
    top, base = 378, 500
    b.append(f'<rect x="36" y="{top - 22}" width="888" height="2" fill="{SLOT}"/>')
    days = s["days"] or [0]
    mx = max(days) or 1
    b.append(ptext("XP GAINED · LAST 30 DAYS", 36, top - 6, 2, MAG))
    b.append(ptext(f"BEST DAY {max(days)}", 924, top - 6, 2, YEL, "end"))
    levels = 9
    ramp = [CYAN, CYAN, "#4fb8ff", PUR, PUR, "#c13cf0", MAG, MAG, YEL]
    step = 888 / len(days)
    bw = max(6, step - 8)
    for i, c in enumerate(days):
        x = 36 + i * step + (step - bw) / 2
        h = 0 if c == 0 else max(1, round(c / mx * levels))
        if h == 0:
            b.append(f'<rect x="{f(x)}" y="{base - 4}" width="{f(bw)}" height="4" fill="{SLOT}"/>')
        for k in range(h):
            yy = base - (k + 1) * 12
            b.append(f'<rect class="blk" x="{f(x)}" y="{yy}" width="{f(bw)}" height="10" fill="{ramp[k]}" '
                     f'style="animation-delay:{.9 + i * .03 + k * .04:.2f}s"/>')
    b.append(f'<rect x="36" y="{base + 2}" width="888" height="2" fill="{PUR}"/>')
    b.append(ptext("-30D", 36, base + 12, 2, DIM))
    b.append(ptext("TODAY", 924, base + 12, 2, DIM, "end"))
    b.append(ptext("INSERT COMMIT", 480, base + 12, 2, CYAN, "middle", 'class="blink"'))

    b.append(scanlines(W, H, 18))
    b.append("</g>")
    b.append(frame(W, H))
    return svg_wrap(W, H, f"<defs>{''.join(defs)}</defs>{''.join(b)}", "".join(css),
                    f"High scores for {s['login']}: " + ", ".join(f"{k.lower()} {v}" for k, v in s["rows"]))


if __name__ == "__main__":
    if "--demo" in sys.argv:
        stats = demo()
    elif "--fixture" in sys.argv:
        stats = parse(json.load(open(sys.argv[sys.argv.index("--fixture") + 1])))
    else:
        token = os.environ.get("GITHUB_TOKEN") or sys.exit("GITHUB_TOKEN is not set")
        stats = parse(fetch(os.environ.get("GH_USER", "PriDev07"), token))
    write("scoreboard.svg", render(stats))
