#!/usr/bin/env python3
"""Generate assets/activity.svg from the GitHub REST API.

Only real numbers leave this script: repository count, distinct languages with
their code share, and the most recent push. Nothing is estimated or invented.

Run locally:      python scripts/build_activity.py
In GitHub Actions: GITHUB_TOKEN is provided by the runner (no PAT needed).

Stdlib only, so no install step is required on a runner.
"""

import json
import os
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone

USER = "Jophin765"
API = "https://api.github.com"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "assets", "activity.svg")

# Midnight-blue palette, matched to the other profile artwork.
BG_TOP = "#050B1B"
BG_MID = "#081430"
BG_BOT = "#0B1D42"
INK = "#EAF6FF"
DIM = "#5A779E"
SOFT = "#8FB7DE"
CYAN = "#59E1FF"
BLUE = "#2E6BFF"
VIOLET = "#8A6BFF"


def api(path):
    req = urllib.request.Request(API + path)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("User-Agent", "jophin765-profile-activity")
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", "Bearer " + token)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def collect():
    user = api("/users/" + USER)
    repos = api("/users/%s/repos?per_page=100&sort=pushed" % USER)
    repos = [r for r in repos if not r.get("fork")]

    bytes_by_lang = {}
    for repo in repos:
        try:
            langs = api("/repos/%s/%s/languages" % (USER, repo["name"]))
        except urllib.error.HTTPError:
            continue
        for name, count in langs.items():
            bytes_by_lang[name] = bytes_by_lang.get(name, 0) + int(count)

    total = sum(bytes_by_lang.values()) or 1
    langs = sorted(bytes_by_lang.items(), key=lambda kv: kv[1], reverse=True)[:5]
    share = [(name, count * 100.0 / total) for name, count in langs]

    pushed = max((r["pushed_at"] for r in repos if r.get("pushed_at")), default=None)
    last_push = datetime.strptime(pushed, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc) if pushed else None

    return {
        "public_repos": user.get("public_repos", len(repos)),
        "languages": len(bytes_by_lang),
        "last_push": last_push.strftime("%Y-%m-%d") if last_push else "—",
        "generated": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "share": share,
        "repos": len(repos),
    }


def svg(data):
    W, H = 960, 320
    rows = []
    top = 142
    gap = 27
    for i, (name, pct) in enumerate(data["share"]):
        y = top + i * gap
        bar_w = max(2.0, 250.0 * pct / 100.0)
        colour = [CYAN, BLUE, VIOLET, CYAN, BLUE][i % 5]
        rows.append(
            '    <text x="480" y="%d" font-family="\'SFMono-Regular\', Consolas, \'Liberation Mono\', Menlo, monospace" '
            'font-size="9.4" letter-spacing="1.6" fill="%s">%s</text>\n'
            '    <rect x="620" y="%d" width="250" height="5" fill="#12233F"/>\n'
            '    <rect x="620" y="%d" width="%.1f" height="5" fill="%s" opacity="0.9"/>\n'
            '    <text x="908" y="%d" text-anchor="end" font-family="\'SFMono-Regular\', Consolas, \'Liberation Mono\', Menlo, monospace" '
            'font-size="9.4" fill="%s">%d%%</text>'
            % (y, SOFT, escape(name.upper()), y - 4, y - 4, bar_w, colour, y, CYAN, round(pct))
        )

    kpis = [
        ("PUBLIC REPOSITORIES", str(data["public_repos"]), 34),
        ("LANGUAGES IN USE", str(data["languages"]), 34),
        ("LAST PUSH", data["last_push"], 24),
    ]
    kpi_svg = []
    for i, (label, value, size) in enumerate(kpis):
        y = 152 + i * 46
        kpi_svg.append(
            '  <text x="52" y="%d" font-family="\'SFMono-Regular\', Consolas, \'Liberation Mono\', Menlo, monospace" '
            'font-size="8.8" letter-spacing="2.2" fill="%s">%s</text>\n'
            '  <text x="420" y="%d" text-anchor="end" font-family="\'Arial Black\', \'Helvetica Neue\', Impact, Arial, sans-serif" '
            'font-size="%d" font-weight="900" fill="url(#numGrad)">%s</text>'
            % (y - 16, DIM, label, y + 8, size, escape(value))
        )

    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 320" width="960" height="320" role="img" aria-labelledby="actTitle actDesc">
  <title id="actTitle">Activity</title>
  <desc id="actDesc">Public repositories, languages by code share and the most recent push, generated from the GitHub API.</desc>

  <defs>
    <linearGradient id="actBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{bg_top}"/>
      <stop offset="0.55" stop-color="{bg_mid}"/>
      <stop offset="1" stop-color="{bg_bot}"/>
    </linearGradient>
    <linearGradient id="numGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#FFFFFF"/>
      <stop offset="0.62" stop-color="#EAF6FF"/>
      <stop offset="1" stop-color="#9BE6FF"/>
    </linearGradient>
    <pattern id="actGrid" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M40 0H0V40" fill="none" stroke="#2E6BFF" stroke-opacity="0.09" stroke-width="0.6"/>
    </pattern>
    <clipPath id="actFrame">
      <path d="M0 0H960V268L908 320H0Z"/>
    </clipPath>
  </defs>

  <g clip-path="url(#actFrame)">
    <rect width="960" height="320" fill="url(#actBg)"/>
    <rect width="960" height="320" fill="url(#actGrid)"/>
    <polygon points="960,0 960,120 856,0" fill="#0D2250" opacity="0.45"/>
    <polygon points="960,0 960,54 912,0" fill="#17306A" opacity="0.3"/>
    <path d="M856 0 960 120" stroke="#2E6BFF" stroke-opacity="0.28" stroke-width="1" fill="none"/>
  </g>

  <path d="M0.5 0.5H959.5V267.6L907.6 319.5H0.5Z" fill="none" stroke="#1B3563" stroke-width="1"/>
  <path d="M1 1H959V266L906.8 319H1Z" fill="none" stroke="#59E1FF" stroke-opacity="0.09" stroke-width="0.8"/>

  <path d="M0 52H960" stroke="#16294E" stroke-width="1" fill="none"/>
  <g fill="#59E1FF">
    <rect x="26" y="23" width="7" height="7" opacity="0.55"/>
    <rect x="44" y="23" width="7" height="7" opacity="0.3"/>
    <rect x="62" y="23" width="7" height="7" opacity="0.75"/>
  </g>
  <text x="908" y="32" text-anchor="end" font-family="'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace" font-size="9" letter-spacing="2.6" fill="#4E6B92">JOPHIN765</text>

  <text x="52" y="88" font-family="'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace" font-size="10" letter-spacing="3.6" fill="{cyan}">ACTIVITY</text>
  <rect x="52" y="98" width="34" height="2" fill="{cyan}"/>

  <text x="480" y="88" font-family="'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace" font-size="10" letter-spacing="3.6" fill="{cyan}">LANGUAGES BY CODE SHARE</text>
  <rect x="480" y="98" width="34" height="2" fill="{cyan}"/>

{rows}

{kpis}

  <path d="M0 282H908" stroke="#16294E" stroke-width="1" fill="none"/>
  <text x="30" y="305" font-family="'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace" font-size="8.6" letter-spacing="2.2" fill="#4E6B92">GENERATED FROM THE GITHUB API</text>
  <text x="908" y="305" text-anchor="end" font-family="'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace" font-size="8.6" letter-spacing="2.2" fill="#59E1FF" opacity="0.85">UPDATED {generated}</text>
</svg>
""".format(
        bg_top=BG_TOP, bg_mid=BG_MID, bg_bot=BG_BOT, cyan=CYAN,
        rows="\n".join(rows), kpis="\n".join(kpi_svg), generated=data["generated"],
    )


def escape(text):
    return (text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def main():
    data = collect()
    if not data["share"]:
        sys.exit("no language data returned; leaving activity.svg untouched")
    path = os.path.normpath(OUT)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(svg(data))
    print("wrote %s  repos=%d languages=%d last_push=%s"
          % (path, data["public_repos"], data["languages"], data["last_push"]))
    for name, pct in data["share"]:
        print("   %-14s %5.1f%%" % (name, pct))


if __name__ == "__main__":
    main()
