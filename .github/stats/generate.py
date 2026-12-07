"""Generate the profile stats cards (assets/stats-calendar.svg and assets/stats-areas.svg).

Reads the last year of contributions from the GitHub GraphQL API and draws:
  * an isometric contribution calendar with streaks;
  * a card that splits commits by area (see config.json) with commits per month.

Usage: GITHUB_TOKEN=... python .github/stats/generate.py
Repos missing from config.json go to `default_area` with a prettified name.
"""
import collections
import datetime as dt
import json
import os
import re
import urllib.request
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONFIG = json.loads((ROOT / ".github/stats/config.json").read_text(encoding="utf-8"))
OUT = ROOT / "assets"

QUERY = """query($login: String!) { user(login: $login) { contributionsCollection {
  totalCommitContributions totalPullRequestContributions totalIssueContributions restrictedContributionsCount
  contributionCalendar { totalContributions weeks { contributionDays { date contributionCount contributionLevel } } }
  commitContributionsByRepository(maxRepositories: 100) { repository { nameWithOwner } contributions { totalCount } }
} } }"""

FONT = "-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif"
BG, BORDER, TEXT, MUTED, SOFT = "#0d1117", "#30363d", "#e6edf3", "#7d8590", "#c9d1d9"
GREEN = "#39d353"
LEVEL = {"NONE": "#161b22", "FIRST_QUARTILE": "#0e4429", "SECOND_QUARTILE": "#006d32",
         "THIRD_QUARTILE": "#26a641", "FOURTH_QUARTILE": "#39d353"}
WIDTH = 800


def fetch():
    token = os.environ["GITHUB_TOKEN"]
    body = json.dumps({"query": QUERY, "variables": {"login": CONFIG["login"]}}).encode()
    req = urllib.request.Request("https://api.github.com/graphql", data=body, headers={
        "Authorization": f"bearer {token}", "Content-Type": "application/json", "User-Agent": "profile-stats"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.load(resp)
    if data.get("errors"):
        raise SystemExit(f"GraphQL error: {data['errors']}")
    return data["data"]["user"]["contributionsCollection"]


def shade(color, factor):
    r, g, b = (int(color[i:i + 2], 16) for i in (1, 3, 5))
    return "#%02x%02x%02x" % tuple(min(255, int(c * factor)) for c in (r, g, b))


def svg(height, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" '
            f'viewBox="0 0 {WIDTH} {height}" font-family="{FONT}" role="img" aria-label="{escape(label)}">'
            f'<rect x="0.5" y="0.5" width="{WIDTH - 1}" height="{height - 1}" rx="6" fill="{BG}" stroke="{BORDER}"/>'
            f'{body}</svg>\n')


def streaks(days):
    counts = [d["contributionCount"] for d in days]
    best = run = 0
    for c in counts:
        run = run + 1 if c else 0
        best = max(best, run)
    current = 0
    # Today without contributions yet does not break the streak.
    for i, c in enumerate(reversed(counts)):
        if c:
            current += 1
        elif i > 0:
            break
    return best, current


def calendar_card(cc):
    weeks = cc["contributionCalendar"]["weeks"]
    total = cc["contributionCalendar"]["totalContributions"]
    days = sorted((d for w in weeks for d in w["contributionDays"]), key=lambda d: d["date"])
    peak = max(d["contributionCount"] for d in days) or 1
    best, current = streaks(days)

    dx, dy, max_h = 10.5, 4.2, 70
    ox, oy = 7 * dx + 24, 96
    cells = []
    for wi, week in enumerate(weeks):
        for d in week["contributionDays"]:
            di = (dt.date.fromisoformat(d["date"]).weekday() + 1) % 7  # Sunday first, like GitHub
            cells.append((wi + di, wi, di, d))
    shapes = []
    for _, wi, di, d in sorted(cells):
        c = d["contributionCount"]
        h = 3 + c / peak * max_h if c else 1.5
        x, y = ox + (wi - di) * dx, oy + (wi + di) * dy
        col = LEVEL[d["contributionLevel"]]
        top = f"{x:.1f},{y-h:.1f} {x+dx:.1f},{y+dy-h:.1f} {x:.1f},{y+2*dy-h:.1f} {x-dx:.1f},{y+dy-h:.1f}"
        left = f"{x-dx:.1f},{y+dy-h:.1f} {x:.1f},{y+2*dy-h:.1f} {x:.1f},{y+2*dy:.1f} {x-dx:.1f},{y+dy:.1f}"
        right = f"{x+dx:.1f},{y+dy-h:.1f} {x:.1f},{y+2*dy-h:.1f} {x:.1f},{y+2*dy:.1f} {x+dx:.1f},{y+dy:.1f}"
        tip = f'{c} contribution{"s" if c != 1 else ""} on {d["date"]}'
        shapes.append(f'<g><title>{tip}</title><polygon points="{left}" fill="{shade(col, .75)}"/>'
                      f'<polygon points="{right}" fill="{shade(col, .55)}"/><polygon points="{top}" fill="{col}"/></g>')
    height = int(oy + (len(weeks) + 7) * dy + 24)

    stats = [("Best streak", f"{best} days"), ("Current streak", f"{current} days"),
             ("Average", f"{total / len(days):.2f} / day")]
    rows = "".join(
        f'<text x="{WIDTH - 24}" y="{36 + i * 20}" text-anchor="end" fill="{MUTED}" font-size="12">{k} '
        f'<tspan fill="{GREEN}" font-weight="600">{v}</tspan></text>' for i, (k, v) in enumerate(stats))
    body = (f'<text x="24" y="38" fill="{TEXT}" font-size="15" font-weight="600">Contribution calendar</text>'
            f'<text x="24" y="58" fill="{MUTED}" font-size="12">{total} contributions in the last year</text>'
            f'{rows}{"".join(shapes)}')
    return svg(height, body, f"{total} contributions in the last year, best streak {best} days")


def pretty(repo):
    name = repo.split("/")[1]
    return re.sub(r"[-_]+", " ", name).strip().title()


def areas_card(cc):
    area_cfg = CONFIG["areas"]
    by_area = {k: collections.Counter() for k in area_cfg}
    for item in cc["commitContributionsByRepository"]:
        repo = item["repository"]["nameWithOwner"]
        info = CONFIG["repos"].get(repo, {})
        area = info.get("area", CONFIG["default_area"])
        by_area[area][info.get("name") or pretty(repo)] += item["contributions"]["totalCount"]
    sums = {k: sum(v.values()) for k, v in by_area.items()}
    total = sum(sums.values()) or 1

    parts = []
    # headline numbers
    col_w = 200
    for i, (key, cfg) in enumerate(area_cfg.items()):
        x = 24 + i * col_w
        pct = f"{sums[key] / total:.0%}"
        parts.append(f'<text x="{x}" y="96" fill="{TEXT}" font-size="28" font-weight="600">{pct}</text>'
                     f'<text x="{x + 64}" y="86" fill="{cfg["color"]}" font-size="12" font-weight="600">{escape(cfg["label"])}</text>'
                     f'<text x="{x + 64}" y="101" fill="{MUTED}" font-size="11">{sums[key]} commits</text>')
    # split bar
    bar_x, bar_w, x = 24, 380, 24.0
    parts.append(f'<clipPath id="bar"><rect x="{bar_x}" y="116" width="{bar_w}" height="10" rx="5"/></clipPath><g clip-path="url(#bar)">')
    for key, cfg in area_cfg.items():
        w = bar_w * sums[key] / total
        parts.append(f'<rect x="{x:.1f}" y="116" width="{w:.1f}" height="10" fill="{cfg["color"]}"/>')
        x += w
    parts.append("</g>")
    # top repositories per area
    for i, (key, cfg) in enumerate(area_cfg.items()):
        x = 24 + i * col_w
        for j, (name, n) in enumerate(by_area[key].most_common(3)):
            y = 154 + j * 20
            parts.append(f'<circle cx="{x + 4}" cy="{y - 4}" r="3.5" fill="{cfg["color"]}"/>'
                         f'<text x="{x + 14}" y="{y}" fill="{SOFT}" font-size="11.5">{escape(name)}</text>'
                         f'<text x="{x + col_w - 22}" y="{y}" fill="{MUTED}" font-size="11.5" text-anchor="end">{n}</text>')
    repos = sum(len(v) for v in by_area.values())
    private = cc["restrictedContributionsCount"]
    if private:
        parts.append(f'<text x="24" y="222" fill="{SOFT}" font-size="11.5"><tspan font-weight="600">+{private}</tspan> '
                     f'contributions in private repositories</text>')
    parts.append(f'<text x="24" y="248" fill="{MUTED}" font-size="11">Public: {cc["totalCommitContributions"]} commits · '
                 f'{cc["totalPullRequestContributions"]} pull requests · {cc["totalIssueContributions"]} issues · '
                 f'{repos} projects</text>')
    parts.append(f'<line x1="430" y1="24" x2="430" y2="244" stroke="{BORDER}"/>')

    # contributions per month
    monthly = collections.OrderedDict()
    for w in cc["contributionCalendar"]["weeks"]:
        for d in w["contributionDays"]:
            monthly[d["date"][:7]] = monthly.get(d["date"][:7], 0) + d["contributionCount"]
    months = list(monthly.items())[-12:]
    top_m = max(months, key=lambda m: m[1])
    mmax = top_m[1] or 1
    bx, base, bh, bw, gap = 454, 222, 136, 22, 4.5
    parts.append(f'<text x="{bx}" y="38" fill="{TEXT}" font-size="13" font-weight="600">Contributions per month</text>'
                 f'<text x="{bx}" y="56" fill="{MUTED}" font-size="11">peak: {top_m[1]} in '
                 f'{dt.date.fromisoformat(top_m[0] + "-01").strftime("%B %Y")}</text>')
    for i, (key, v) in enumerate(months):
        h = max(2.0, v / mmax * bh)
        x = bx + i * (bw + gap)
        label = dt.date.fromisoformat(key + "-01").strftime("%b")
        parts.append(f'<rect x="{x:.1f}" y="{base - h:.1f}" width="{bw}" height="{h:.1f}" rx="3" fill="{GREEN}" '
                     f'opacity="{0.4 + 0.6 * v / mmax:.2f}"><title>{v} contributions in {key}</title></rect>'
                     f'<text x="{x + bw / 2:.1f}" y="{base + 16}" fill="{MUTED}" font-size="10" text-anchor="middle">{label}</text>')

    title = ('<text x="24" y="38" fill="#e6edf3" font-size="15" font-weight="600">Where my commits went</text>'
             f'<text x="24" y="56" fill="{MUTED}" font-size="11">public repositories, last 12 months · updated daily</text>')
    split = ", ".join(f'{sums[k] / total:.0%} {c["label"]}' for k, c in area_cfg.items())
    return svg(270, title + "".join(parts), f"Commits by area in the last year: {split}")


def main():
    cc = fetch()
    OUT.mkdir(exist_ok=True)
    (OUT / "stats-calendar.svg").write_text(calendar_card(cc), encoding="utf-8")
    (OUT / "stats-areas.svg").write_text(areas_card(cc), encoding="utf-8")


if __name__ == "__main__":
    main()
