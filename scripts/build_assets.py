"""Build the animated SVG cards used in the profile README.

Usage:
  python scripts/build_assets.py                 # fetch live data from the GitHub API
  python scripts/build_assets.py --snapshot data/snapshot.json   # build from saved data

Writes assets/open-source.svg and assets/languages.svg. Uses GITHUB_TOKEN
from the environment when it is set (the workflow passes it in).
"""

import argparse
import json
import os
import re
import urllib.request
from datetime import datetime, timezone
from html import escape

USER = "SKVKPandey"
UPSTREAM = "apache/fineract"
OUT = os.path.join(os.path.dirname(__file__), "..", "assets")

STYLE = """
<style>
  .bg { fill: #ffffff; stroke: #d0d7de; }
  .t1 { fill: #1f2328; font: 600 18px -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif; }
  .t2 { fill: #1f2328; font: 500 13px -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif; }
  .mut { fill: #59636e; font: 400 12px -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif; }
  .num { fill: #1f2328; font: 600 12px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }
  .add { fill: #1a7f37; }
  .del { fill: #cf222e; }
  .bar { fill: #0969da; }
  .track { fill: #eff2f5; }
  .pill-m { fill: #8250df; }
  .pill-o { fill: #1a7f37; }
  .num-in { fill: #ffffff; font: 600 12px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }
  .pill-t { fill: #ffffff; font: 600 11px -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif; }
  @media (prefers-color-scheme: dark) {
    .bg { fill: #0d1117; stroke: #30363d; }
    .t1, .t2, .num { fill: #e6edf3; }
    .mut { fill: #9198a1; }
    .add { fill: #3fb950; }
    .del { fill: #f85149; }
    .bar { fill: #4493f8; }
    .track { fill: #21262d; }
  }
  .grow { transform-box: fill-box; transform-origin: left center; animation: grow 1.2s ease-out both; }
  .fade { animation: fade 0.8s ease-out both; }
  @keyframes grow { from { transform: scaleX(0); } to { transform: scaleX(1); } }
  @keyframes fade { from { opacity: 0; } to { opacity: 1; } }
  @media (prefers-reduced-motion: reduce) { .grow, .fade { animation: none; } }
</style>
"""


def api(path):
    req = urllib.request.Request("https://api.github.com/" + path, headers={"Accept": "application/vnd.github+json", "User-Agent": USER})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", "Bearer " + token)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def fetch_live():
    found = api(f"search/issues?q=repo:{UPSTREAM}+author:{USER}+is:pr&per_page=100")
    prs = []
    for item in found.get("items", []):
        p = api(f"repos/{UPSTREAM}/pulls/{item['number']}")
        m = re.match(r"\s*(FINERACT-\d+)\s*:?\s*(.*)", p["title"])
        prs.append({
            "number": p["number"],
            "ticket": m.group(1) if m else "",
            "title": m.group(2) if m else p["title"],
            "additions": p["additions"], "deletions": p["deletions"], "files": p["changed_files"],
            "created": p["created_at"], "merged": p["merged_at"],
            "state": "merged" if p["merged_at"] else ("open" if p["state"] == "open" else "closed"),
        })
    repos = api(f"users/{USER}/repos?per_page=100&type=owner")
    langs = {}
    for r in repos:
        if r["private"] or r["fork"] or r["name"] == USER:
            continue
        k = r["language"] or "Other"
        langs[k] = langs.get(k, 0) + 1
    try:
        split = fetch_split()
    except Exception as e:  # keep the other cards working if GraphQL is unavailable
        print("split failed:", e)
        split = None
    return {"generated": datetime.now(timezone.utc).strftime("%Y-%m-%d"), "prs": prs, "languages": langs, "contributions": fetch_contributions(), "split": split}


def graphql(query, token):
    req = urllib.request.Request("https://api.github.com/graphql", data=json.dumps({"query": query}).encode(),
                                 headers={"Authorization": "Bearer " + token, "User-Agent": USER, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        out = json.load(r)
    if out.get("errors"):
        raise RuntimeError(out["errors"])
    return out["data"]


def fetch_split():
    """Public and private numbers. PROFILE_TOKEN (Shashank's own read-only token) sees private repos;
    without it, private repo count comes from data/repo_counts.json and private contributions
    are the ones GitHub reports as restricted."""
    counts_path = os.path.join(os.path.dirname(__file__), "..", "data", "repo_counts.json")
    manual = json.load(open(counts_path)) if os.path.exists(counts_path) else {}
    own = os.environ.get("PROFILE_TOKEN")
    token = own or os.environ.get("GITHUB_TOKEN")
    if not token:
        return None
    q = """query { user(login: "%s") {
      pub: repositories(ownerAffiliations: OWNER, privacy: PUBLIC) { totalCount }
      priv: repositories(ownerAffiliations: OWNER, privacy: PRIVATE) { totalCount }
      contributionsCollection { restrictedContributionsCount contributionCalendar { totalContributions }
        commitContributionsByRepository(maxRepositories: 100) { repository { isPrivate } contributions { totalCount } } } } }""" % USER
    u = graphql(q, token)["user"]
    cc = u["contributionsCollection"]
    total = cc["contributionCalendar"]["totalContributions"]
    restricted = cc["restrictedContributionsCount"]
    private_commits = sum(r["contributions"]["totalCount"] for r in cc["commitContributionsByRepository"] if r["repository"]["isPrivate"])
    private = restricted if not own else private_commits + restricted
    forks = sum(1 for r in api(f"users/{USER}/repos?per_page=100&type=owner") if r["fork"] and not r["private"])
    split = {
        "public_repos": u["pub"]["totalCount"],
        "public_forks": forks,
        "private_repos": u["priv"]["totalCount"] if own else manual.get("private_repos", 0),
        "contrib_total": total,
        "contrib_private": private,
        "contrib_public": total - private,
        "source": "own token" if own else "workflow token",
    }
    print("split:", json.dumps(split))
    return split


def fetch_contributions():
    req = urllib.request.Request(f"https://github.com/users/{USER}/contributions", headers={"User-Agent": USER})
    with urllib.request.urlopen(req, timeout=30) as r:
        html = r.read().decode("utf-8", "replace")
    tips = {}
    for m in re.finditer(r'<tool-tip[^>]*\bfor="([^"]+)"[^>]*>(.*?)</tool-tip>', html, re.S):
        tips[m.group(1)] = m.group(2).strip()
    days = []
    for m in re.finditer(r'<td[^>]*ContributionCalendar-day[^>]*>', html):
        tag = m.group(0)
        date = re.search(r'data-date="([\d-]+)"', tag)
        tid = re.search(r'\bid="([^"]+)"', tag)
        if not date or not tid:
            continue
        tip = tips.get(tid.group(1), "")
        n = re.match(r"(\d+|No) contribution", tip)
        lvl = re.search(r'data-level="(\d)"', tag)
        days.append((date.group(1), 0 if not n or n.group(1) == "No" else int(n.group(1)), int(lvl.group(1)) if lvl else None))
    days.sort()
    if not days:
        raise RuntimeError("contribution calendar not found")
    last = datetime.fromisoformat(days[-1][0])
    months = {}
    for d, c, _ in days:
        months[d[:7]] = months.get(d[:7], 0) + c
    keys = sorted(months)[-13:]
    return {
        "total": sum(c for _, c, _ in days),
        "last30": sum(c for d, c, _ in days if (last - datetime.fromisoformat(d)).days < 30),
        "months": [[k, months[k]] for k in keys],
        "days": [list(x) for x in days],
    }


def hours(a, b):
    if not a or not b:
        return None
    fa = datetime.fromisoformat(a.replace("Z", "+00:00"))
    fb = datetime.fromisoformat(b.replace("Z", "+00:00"))
    return (fb - fa).total_seconds() / 3600


def open_source_svg(data):
    prs = sorted([p for p in data["prs"] if p["state"] != "closed"], key=lambda p: p["number"])
    merged = [p for p in prs if p["state"] == "merged"]
    w, row = 840, 46
    top = 92
    h = top + max(1, len(prs)) * row + 40
    maxlines = max([p["additions"] + p["deletions"] for p in prs] + [1])
    bar_x, bar_w = 520, 200
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Pull requests by Shashank to Apache Fineract">', STYLE,
             f'<rect class="bg" x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10"/>',
             '<text class="t1" x="24" y="38">Apache Fineract · type-safe SQL migration (FSIP-6)</text>',
             f'<text class="mut" x="24" y="62">{len(prs)} pull requests · {len(merged)} merged · lines added and removed per PR</text>']
    for i, p in enumerate(prs):
        y = top + i * row
        d = 0.15 * i
        hrs = hours(p["created"], p["merged"])
        when = f"merged in {hrs:.0f} h" if hrs is not None else "in review"
        parts.append(f'<g class="fade" style="animation-delay:{d:.2f}s">')
        parts.append(f'<text class="num" x="24" y="{y+15}">#{p["number"]}</text>')
        parts.append(f'<text class="t2" x="86" y="{y+15}">{escape(p["ticket"])}</text>')
        title = p["title"] if len(p["title"]) <= 58 else p["title"][:57] + "…"
        parts.append(f'<text class="mut" x="86" y="{y+33}">{escape(title)}</text>')
        aw = bar_w * p["additions"] / maxlines
        dw = bar_w * p["deletions"] / maxlines
        parts.append(f'<rect class="track" x="{bar_x}" y="{y+6}" width="{bar_w}" height="10" rx="5"/>')
        parts.append(f'<rect class="add grow" style="animation-delay:{d+0.2:.2f}s" x="{bar_x}" y="{y+6}" width="{aw:.1f}" height="10" rx="5"/>')
        parts.append(f'<rect class="del grow" style="animation-delay:{d+0.5:.2f}s" x="{bar_x+aw:.1f}" y="{y+6}" width="{dw:.1f}" height="10" rx="5"/>')
        parts.append(f'<text class="mut" x="{bar_x}" y="{y+33}">+{p["additions"]} / −{p["deletions"]} · {when}</text>')
        pill = "pill-m" if p["state"] == "merged" else "pill-o"
        parts.append(f'<rect class="{pill}" x="{w-92}" y="{y+2}" width="68" height="20" rx="10"/>')
        parts.append(f'<text class="pill-t" x="{w-58}" y="{y+16}" text-anchor="middle">{"Merged" if p["state"] == "merged" else "Open"}</text>')
        parts.append('</g>')
    parts.append(f'<text class="mut" x="24" y="{h-16}">Updated {data["generated"]} from the GitHub API</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def languages_svg(data):
    items = sorted(data["languages"].items(), key=lambda kv: (-kv[1], kv[0]))[:8]
    total = sum(v for _, v in items) or 1
    w, row, top = 840, 30, 76
    h = top + len(items) * row + 14
    label_w, bar_x, bar_w = 150, 180, 560
    mx = max(v for _, v in items) if items else 1
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Public repositories by main language">', STYLE,
             f'<rect class="bg" x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10"/>',
             '<text class="t1" x="24" y="38">Public repositories by main language</text>',
             f'<text class="mut" x="24" y="60">{total} original public repos, forks left out</text>']
    for i, (k, v) in enumerate(items):
        y = top + i * row
        d = 0.1 * i
        bw = bar_w * v / mx
        parts.append(f'<text class="t2" x="24" y="{y+14}">{escape(k)}</text>')
        parts.append(f'<rect class="track" x="{bar_x}" y="{y+3}" width="{bar_w}" height="14" rx="7"/>')
        parts.append(f'<rect class="bar grow" style="animation-delay:{d:.2f}s" x="{bar_x}" y="{y+3}" width="{bw:.1f}" height="14" rx="7"/>')
        inside = bw >= bar_w - 40
        cls = "num-in" if inside else "num"
        parts.append(f'<text class="{cls} fade" style="animation-delay:{d+0.6:.2f}s" x="{bar_x + bw - 26 if inside else bar_x + bw + 8:.1f}" y="{y+14}">{v}</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def activity_svg(data):
    c = data["contributions"]
    months = c["months"]
    w, h = 840, 300
    cx, cy, cw, ch = 300, 74, 510, 160
    mx = max([v for _, v in months] + [1])
    n = len(months)
    slot = cw / n
    bw = min(26, slot * 0.62)
    best = max(months, key=lambda kv: kv[1])
    name = lambda k: datetime.strptime(k, "%Y-%m").strftime("%b")
    long = lambda k: datetime.strptime(k, "%Y-%m").strftime("%b %Y")
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="GitHub contributions per month over the last year">', STYLE,
             '<style>.axis { stroke: #d0d7de; } .big { fill: #1f2328; font: 600 32px -apple-system, \'Segoe UI\', Helvetica, Arial, sans-serif; } .bar-v { transform-box: fill-box; transform-origin: center bottom; animation: rise 1s cubic-bezier(.2,.8,.2,1) both; } @keyframes rise { from { transform: scaleY(0); } to { transform: scaleY(1); } } @media (prefers-color-scheme: dark) { .big { fill: #e6edf3; } .axis { stroke: #30363d; } } @media (prefers-reduced-motion: reduce) { .bar-v { animation: none; } }</style>',
             f'<rect class="bg" x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10"/>',
             '<text class="t1" x="24" y="38">Contributions on GitHub, month by month</text>']
    stats = [(f'{c["total"]:,}', "in the last 12 months"), (f'{c["last30"]:,}', "in the last 30 days"), (f'{best[1]:,}', f"in {long(best[0])}, the busiest month")]
    for i, (big, small) in enumerate(stats):
        y = 100 + i * 66
        parts.append(f'<g class="fade" style="animation-delay:{0.2 + i * 0.35:.2f}s"><text class="big" x="24" y="{y}">{big}</text><text class="mut" x="24" y="{y + 18}">{escape(small)}</text></g>')
    parts.append(f'<line class="axis" x1="{cx}" y1="{cy + ch}" x2="{cx + cw}" y2="{cy + ch}"/>')
    for i, (k, v) in enumerate(months):
        x = cx + i * slot + (slot - bw) / 2
        bh = max(2, ch * v / mx)
        d = 0.3 + i * 0.12
        cls = "bar" if k != best[0] else "add"
        parts.append(f'<rect class="{cls} bar-v" style="animation-delay:{d:.2f}s" x="{x:.1f}" y="{cy + ch - bh:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="4"/>')
        parts.append(f'<text class="num fade" style="animation-delay:{d + 0.6:.2f}s" x="{x + bw / 2:.1f}" y="{cy + ch - bh - 6:.1f}" text-anchor="middle">{v}</text>')
        parts.append(f'<text class="mut" x="{x + bw / 2:.1f}" y="{cy + ch + 18}" text-anchor="middle">{name(k)}</text>')
    parts.append(f'<text class="mut" x="{cx + cw}" y="{h - 16}" text-anchor="end">Public contribution calendar, {long(months[-1][0])} so far · updated {data["generated"]}</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def map_svg(data):
    days = data["contributions"].get("days") or []
    split = data.get("split")
    if not days:
        return None
    counts = [c for _, c, _ in days if c]
    qs = sorted(counts)
    def level(c, l):
        if l is not None:
            return l
        if not c:
            return 0
        r = qs.index(c) / max(1, len(qs) - 1)
        return 1 + min(3, int(r * 4))
    first = datetime.fromisoformat(days[0][0])
    offset = (first.weekday() + 1) % 7  # GitHub weeks start on Sunday
    w = 840
    x0, y0, cell, gap = 56, 72, 11, 3
    step = cell + gap
    grid_h = 7 * step
    h = y0 + grid_h + (178 if split else 40)
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Contribution map for the last 12 months, with public and private repositories and contributions">', STYLE,
             """<style>
  .l0 { fill: #ebedf0; } .l1 { fill: #9be9a8; } .l2 { fill: #40c463; } .l3 { fill: #30a14e; } .l4 { fill: #216e39; }
  .pub { fill: #0969da; } .prv { fill: #8250df; }
  .big2 { fill: #1f2328; font: 600 20px -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif; }
  .c { transform-box: fill-box; transform-origin: center; animation: pop .5s cubic-bezier(.2,.9,.3,1.3) both; }
  @keyframes pop { from { opacity: 0; transform: scale(.2); } to { opacity: 1; transform: scale(1); } }
  @media (prefers-color-scheme: dark) {
    .l0 { fill: #161b22; } .l1 { fill: #0e4429; } .l2 { fill: #006d32; } .l3 { fill: #26a641; } .l4 { fill: #39d353; }
    .pub { fill: #4493f8; } .prv { fill: #a371f7; } .big2 { fill: #e6edf3; }
  }
  @media (prefers-reduced-motion: reduce) { .c { animation: none; } }
</style>""",
             f'<rect class="bg" x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10"/>',
             f'<text class="t1" x="24" y="38">{data["contributions"]["total"]:,} contributions in the last 12 months</text>']
    # legend
    lx = w - 24 - 5 * 14 - 70
    parts.append(f'<text class="mut" x="{lx}" y="38">Less</text>')
    for i in range(5):
        parts.append(f'<rect class="l{i}" x="{lx + 32 + i * 14}" y="28" width="{cell}" height="{cell}" rx="2"/>')
    parts.append(f'<text class="mut" x="{lx + 32 + 5 * 14 + 4}" y="38">More</text>')
    # weekday labels
    for r, name in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        parts.append(f'<text class="mut" x="24" y="{y0 + r * step + 9}">{name}</text>')
    seen = set()
    for i, (d, c, l) in enumerate(days):
        k = i + offset
        col, row = k // 7, k % 7
        x, y = x0 + col * step, y0 + row * step
        dt = datetime.fromisoformat(d)
        if dt.day <= 7 and row == 0 or (dt.day == 1):
            mkey = d[:7]
            if mkey not in seen and col < 52:
                seen.add(mkey)
                parts.append(f'<text class="mut" x="{x}" y="{y0 - 8}">{dt.strftime("%b")}</text>')
        delay = col * 0.035 + row * 0.01
        parts.append(f'<rect class="c l{level(c, l)}" style="animation-delay:{delay:.2f}s" x="{x}" y="{y}" width="{cell}" height="{cell}" rx="2"><title>{c} on {d}</title></rect>')
    if split:
        ctot = data["contributions"]["total"]
        cprv = min(split["contrib_private"], ctot)
        cpub = ctot - cprv
        rows = [
            ("Repositories", split["public_repos"], split["private_repos"], f'{split["public_repos"]} public ({split.get("public_forks", 0)} forks) · {split["private_repos"]} private'),
            ("Contributions, 12 months", cpub, cprv, f'{cpub:,} public · {cprv:,} private'),
        ]
        by = y0 + grid_h + 34
        bx, bw = 250, 450
        for j, (label, pub, prv, text) in enumerate(rows):
            y = by + j * 52
            tot = max(1, pub + prv)
            pw = bw * pub / tot
            d = 2.0 + j * 0.4
            parts.append(f'<text class="t2" x="24" y="{y + 12}">{label}</text>')
            parts.append(f'<text class="big2 fade" style="animation-delay:{d:.2f}s" x="24" y="{y + 36}">{pub + prv:,}</text>')
            parts.append(f'<rect class="track" x="{bx}" y="{y}" width="{bw}" height="16" rx="8"/>')
            parts.append(f'<rect class="pub grow" style="animation-delay:{d:.2f}s" x="{bx}" y="{y}" width="{pw:.1f}" height="16" rx="8"/>')
            parts.append(f'<rect class="prv grow" style="animation-delay:{d + 0.5:.2f}s" x="{bx + pw:.1f}" y="{y}" width="{bw - pw:.1f}" height="16" rx="8"/>')
            parts.append(f'<text class="mut fade" style="animation-delay:{d + 0.8:.2f}s" x="{bx}" y="{y + 34}">{text}</text>')
            parts.append(f'<text class="num fade" style="animation-delay:{d + 0.8:.2f}s" x="{bx + bw + 10}" y="{y + 13}">{round(100 * pub / tot)}% public</text>')
        parts.append(f'<text class="mut" x="24" y="{h - 16}">Private repos hold client, company and coursework code · updated {data["generated"]}</text>')
    else:
        parts.append(f'<text class="mut" x="24" y="{h - 16}">Public contribution calendar · updated {data["generated"]}</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--snapshot")
    args = ap.parse_args()
    if args.snapshot:
        with open(args.snapshot) as f:
            data = json.load(f)
    else:
        data = fetch_live()
    os.makedirs(OUT, exist_ok=True)
    cards = [("open-source.svg", open_source_svg(data)), ("languages.svg", languages_svg(data))]
    if data.get("contributions"):
        m = map_svg(data)
        if m:
            cards.append(("contribution-map.svg", m))
    for name, svg in cards:
        path = os.path.join(OUT, name)
        old = open(path).read() if os.path.exists(path) else None
        # Keep the date line from causing a change when nothing else did.
        strip = lambda s: re.sub(r"[Uu]pdated \d{4}-\d{2}-\d{2}", "", s or "")
        if old is not None and strip(old) == strip(svg):
            continue
        with open(path, "w") as f:
            f.write(svg)


if __name__ == "__main__":
    main()
