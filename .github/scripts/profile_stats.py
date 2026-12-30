#!/usr/bin/env python3
# Copyright (c) 2026 Danaco Official | Danaco Holding Group Sp. z o.o. All rights reserved.
# Use is subject to license terms: see the LICENSE file or https://www.danaco-group.pl
# https://github.com/DanacoOfficial | support@danaco-group.pl
"""Builds the engineering statistics of the DanacoGroup profile.

Reads the repositories of the two organizations and the contributions of the account through the GitHub GraphQL API,
then rewrites the README section between the markers ``<!-- profile-stats:start -->`` and
``<!-- profile-stats:end -->`` and the images ``assets/metrics.svg`` and ``assets/languages.svg``.

Environment:
    STATS_TOKEN       token with read access to the repositories of both organizations (required)
    STATS_ORG         organization of the public product pages (default DanacoOfficial)
    STATS_SOURCE_ORG  organization of the private source repositories (default DanacoCode)
    STATS_ROOT        repository root (default: two levels above this file)

A product has a source repository and a public page of the same name. The figures count the source repository and
leave the page out; a public repository without a source repository counts itself.

Catalog: ``profile/catalog.json`` assigns repositories to domains; repositories outside the catalog go to "Other".
"""
from __future__ import annotations

import datetime as dt
import html
import json
import os
import pathlib
import sys
import urllib.request

API = "https://api.github.com/graphql"
ROOT = pathlib.Path(os.environ.get("STATS_ROOT", pathlib.Path(__file__).resolve().parents[2]))
ORG = os.environ.get("STATS_ORG", "DanacoOfficial")
SOURCE_ORG = os.environ.get("STATS_SOURCE_ORG", "DanacoCode")
START, END = "<!-- profile-stats:start -->", "<!-- profile-stats:end -->"
#: Languages from which a repository counts as multi-language.
MULTI_LANGUAGE = 4
BLUE, YELLOW = "#1aa0dc", "#f5c400"
PALETTE = ["#1f2d5a", "#1aa0dc", "#f5c400", "#2f6fb5", "#7fc8ec", "#3d4f80", "#9aa7c2", "#d9a400", "#0e6e9c", "#c5cde0", "#e4e8f0"]

REPOSITORIES = """
query($org: String!, $cursor: String) {
  organization(login: $org) {
    repositories(first: 50, after: $cursor, orderBy: {field: PUSHED_AT, direction: DESC}) {
      pageInfo { hasNextPage endCursor }
      nodes {
        name description url isPrivate isArchived isFork pushedAt diskUsage
        primaryLanguage { name }
        languages(first: 20) { edges { size node { name } } }
        defaultBranchRef { target { ... on Commit { history { totalCount } } } }
      }
    }
  }
}"""

CONTRIBUTIONS = """
query($from: DateTime!, $to: DateTime!) {
  viewer {
    login createdAt
    contributionsCollection(from: $from, to: $to) {
      totalCommitContributions totalPullRequestContributions totalPullRequestReviewContributions
      totalIssueContributions restrictedContributionsCount totalRepositoriesWithContributedCommits
      contributionCalendar { totalContributions }
    }
  }
}"""


def graphql(query: str, variables: dict) -> dict:
    token = os.environ.get("STATS_TOKEN")
    if not token:
        sys.exit("STATS_TOKEN is not set")
    body = json.dumps({"query": query, "variables": variables}).encode()
    request = urllib.request.Request(API, data=body, headers={
        "Authorization": f"Bearer {token}", "Content-Type": "application/json", "User-Agent": "danaco-profile-stats"})
    with urllib.request.urlopen(request, timeout=60) as response:
        payload = json.load(response)
    if payload.get("errors"):
        sys.exit(f"GraphQL error: {payload['errors']}")
    return payload["data"]


def repositories(org: str) -> list[dict]:
    """Returns the active repositories of an organization without the forks."""
    items, cursor = [], None
    while True:
        page = graphql(REPOSITORIES, {"org": org, "cursor": cursor})["organization"]["repositories"]
        items.extend(node for node in page["nodes"] if not node["isFork"] and not node["isArchived"])
        if not page["pageInfo"]["hasNextPage"]:
            return items
        cursor = page["pageInfo"]["endCursor"]


def contributions(days: int) -> dict:
    to = dt.datetime.now(dt.timezone.utc)
    start = to - dt.timedelta(days=days)
    data = graphql(CONTRIBUTIONS, {"from": start.isoformat(), "to": to.isoformat()})
    return data["viewer"]["contributionsCollection"]


def commits(repo: dict) -> int:
    ref = repo.get("defaultBranchRef") or {}
    return ((ref.get("target") or {}).get("history") or {}).get("totalCount", 0)


def number(value: int) -> str:
    return f"{value:,}"


def language_totals(repos: list[dict]) -> list[tuple[str, int]]:
    totals: dict[str, int] = {}
    for repo in repos:
        for edge in repo["languages"]["edges"]:
            totals[edge["node"]["name"]] = totals.get(edge["node"]["name"], 0) + edge["size"]
    return sorted(totals.items(), key=lambda item: -item[1])


def svg_metrics(cards: list[tuple[str, str]]) -> str:
    width, height, columns = 960, 210, 4
    cell = width // columns
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="Engineering metrics">',
             '<style>.v{font:700 34px "Segoe UI",Helvetica,Arial,sans-serif;fill:#1f2d5a}.l{font:400 14px "Segoe UI",Helvetica,Arial,sans-serif;fill:#5b6b8c}'
             '@media (prefers-color-scheme:dark){.v{fill:#e8edf7}.l{fill:#9aa7c2}.c{fill:#161b2e;stroke:#2a3352}}</style>']
    for index, (value, label) in enumerate(cards):
        x, y = (index % columns) * cell, (index // columns) * 105
        parts.append(f'<rect class="c" x="{x + 6}" y="{y + 6}" width="{cell - 12}" height="93" rx="10" fill="#f6f8fc" stroke="#e1e6f0"/>')
        parts.append(f'<rect x="{x + 6}" y="{y + 6}" width="4" height="93" rx="2" fill="{YELLOW if index % 2 else BLUE}"/>')
        parts.append(f'<text class="v" x="{x + 26}" y="{y + 55}">{html.escape(value)}</text>')
        parts.append(f'<text class="l" x="{x + 26}" y="{y + 82}">{html.escape(label)}</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def svg_languages(totals: list[tuple[str, int]]) -> str:
    width, top = 960, totals[:10]
    grand = sum(size for _, size in totals) or 1
    rest = grand - sum(size for _, size in top)
    if rest > 0:
        top = top + [("Other", rest)]
    rows = (len(top) + 3) // 4
    height = 60 + rows * 28
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="Languages by code size">',
             '<style>.t{font:400 14px "Segoe UI",Helvetica,Arial,sans-serif;fill:#1f2d5a}@media (prefers-color-scheme:dark){.t{fill:#e8edf7}}</style>',
             f'<clipPath id="r"><rect x="6" y="8" width="{width - 12}" height="16" rx="8"/></clipPath><g clip-path="url(#r)">']
    x = 6.0
    for index, (_, size) in enumerate(top):
        span = (width - 12) * size / grand
        parts.append(f'<rect x="{x:.2f}" y="8" width="{span + 0.5:.2f}" height="16" fill="{PALETTE[index % len(PALETTE)]}"/>')
        x += span
    parts.append("</g>")
    for index, (name, size) in enumerate(top):
        cx, cy = 10 + (index % 4) * 240, 52 + (index // 4) * 28
        parts.append(f'<circle cx="{cx + 6}" cy="{cy - 5}" r="6" fill="{PALETTE[index % len(PALETTE)]}"/>')
        parts.append(f'<text class="t" x="{cx + 20}" y="{cy}">{html.escape(name)} {100 * size / grand:.1f}%</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def counted(pages: list[dict], sources: list[dict]) -> list[dict]:
    """Returns the repositories that the figures count: the sources and the pages without a source."""
    names = {repo["name"] for repo in sources}
    return sources + [repo for repo in pages if repo["name"] not in names]


def catalog_section(pages: list[dict], sources: list[dict]) -> list[str]:
    """Returns the catalog: a row per public page with the stack and the commits of its source repository."""
    catalog = json.loads((ROOT / "profile" / "catalog.json").read_text(encoding="utf-8"))
    by_name = {repo["name"]: repo for repo in pages}
    source_of = {repo["name"]: repo for repo in sources}
    placed: set[str] = set()
    lines: list[str] = []
    for group in catalog["groups"]:
        members = [by_name[name] for name in group["repositories"] if name in by_name]
        if not members:
            continue
        lines += ["", f"#### {group['title']}", "", group["summary"], "",
                  "| Repository | Scope | Stack | Commits |", "|---|---|---|--:|"]
        for repo in members:
            placed.add(repo["name"])
            lines.append(row(repo, source_of))
    skipped = placed | set(catalog.get("hidden", []))
    others = [repo for name, repo in by_name.items() if name not in skipped and not repo["isPrivate"]]
    if others:
        lines += ["", "#### Other", "", "| Repository | Scope | Stack | Commits |", "|---|---|---|--:|"]
        lines += [row(repo, source_of) for repo in sorted(others, key=lambda item: item["name"])]
    return lines


def row(repo: dict, source_of: dict[str, dict]) -> str:
    source = source_of.get(repo["name"], repo)
    edges = sorted(source["languages"]["edges"], key=lambda edge: -edge["size"])[:3]
    stack = ", ".join(edge["node"]["name"] for edge in edges) or "—"
    name = f"[{repo['name']}]({repo['url']})" if not repo["isPrivate"] else f"{repo['name']} <sub>private</sub>"
    scope = (repo["description"] or "").replace("|", "\\|")
    return f"| {name} | {scope} | {stack} | {number(commits(source))} |"


def main() -> None:
    pages, sources = repositories(ORG), repositories(SOURCE_ORG)
    if not sources:
        sys.exit(f"STATS_TOKEN reads no repository of {SOURCE_ORG}; the figures would leave out the source code")
    year, quarter = contributions(365), contributions(90)
    active = counted(pages, sources)
    since = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=90)).strftime("%Y-%m-%dT%H:%M:%SZ")
    changed = sum(1 for repo in active if (repo["pushedAt"] or "") >= since)
    totals = language_totals(active)
    monorepos = sum(1 for repo in active if len(repo["languages"]["edges"]) >= MULTI_LANGUAGE)
    cards = [
        (number(len(active)), "source repositories"),
        (number(sum(commits(repo) for repo in active)), "commits on default branches"),
        (number(quarter["totalCommitContributions"]), "commits in the last 90 days"),
        (number(quarter["totalPullRequestContributions"]), "pull requests in the last 90 days"),
        (number(year["contributionCalendar"]["totalContributions"]), "contributions in the last year"),
        (number(len(totals)), "languages and formats"),
        (number(monorepos), "multi-language repositories"),
        (number(changed), "repositories changed in 90 days"),
    ]
    assets = ROOT / "assets"
    assets.mkdir(exist_ok=True)
    (assets / "metrics.svg").write_text(svg_metrics(cards) + "\n", encoding="utf-8")
    (assets / "languages.svg").write_text(svg_languages(totals) + "\n", encoding="utf-8")
    today = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    section = [START, "", '<img src="assets/metrics.svg" alt="Engineering metrics" width="100%">', "",
               "**Languages by code size across the source repositories**", "",
               '<img src="assets/languages.svg" alt="Languages by code size" width="100%">', "",
               "### Repository catalog"]
    section += catalog_section(pages, sources)
    section += ["", "Stack and commits come from the source repository of each product. The totals also include internal repositories that are not listed here.", "", f"<sub>Generated {today} from the GitHub API by `.github/scripts/profile_stats.py`.</sub>", "", END]
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    head, _, rest = text.partition(START)
    _, _, tail = rest.partition(END)
    readme.write_text(head + "\n".join(section) + tail, encoding="utf-8")


if __name__ == "__main__":
    main()
