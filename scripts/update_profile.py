"""Update dynamic profile sections inside README.md:
1. <!-- START_OSS --> ... <!-- END_OSS -->: verified external Pull Requests authored by NJ555.
2. <!-- START_LC --> ... <!-- END_LC -->: live LeetCode telemetry from leetcode.com/graphql.

Uses Python standard library only (zero third-party dependencies).
Preserves existing README values gracefully if any external API fails or rate-limits.
"""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

GH_USERNAME = "NJ555"
LC_USERNAME = "55NJ555"
GH_API_URL = (
    f"https://api.github.com/search/issues?"
    f"q=author:{GH_USERNAME}+type:pr+-user:{GH_USERNAME}&sort=updated&order=desc&per_page=10"
)
LC_GRAPHQL_URL = "https://leetcode.com/graphql"
README_PATH = Path(__file__).resolve().parent.parent / "README.md"

OSS_START = "<!-- START_OSS -->"
OSS_END = "<!-- END_OSS -->"
LC_START = "<!-- START_LC -->"
LC_END = "<!-- END_LC -->"


def fetch_external_prs() -> list[dict] | None:
    headers = {
        "User-Agent": f"{GH_USERNAME}-profile-updater",
        "Accept": "application/vnd.github+json",
    }
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if token:
        headers["Authorization"] = f"Bearer {token}"

    req = urllib.request.Request(GH_API_URL, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            if resp.status != 200:
                print(f"GitHub API HTTP {resp.status}; preserving OSS section.", file=sys.stderr)
                return None
            payload = json.loads(resp.read().decode("utf-8"))
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        print(f"GitHub API failed ({exc}); preserving OSS section.", file=sys.stderr)
        return None

    items = payload.get("items")
    return items if isinstance(items, list) else None


def fetch_leetcode_stats() -> dict | None:
    query = {
        "query": """
        query userStats($username: String!) {
          matchedUser(username: $username) {
            submitStats: submitStatsGlobal {
              acSubmissionNum { difficulty count }
            }
          }
          userContestRanking(username: $username) {
            rating
            topPercentage
            badge { name }
          }
        }
        """,
        "variables": {"username": LC_USERNAME},
    }
    req = urllib.request.Request(
        LC_GRAPHQL_URL,
        data=json.dumps(query).encode("utf-8"),
        headers={
            "User-Agent": "Mozilla/5.0",
            "Content-Type": "application/json",
            "Referer": f"https://leetcode.com/u/{LC_USERNAME}/",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            if resp.status != 200:
                print(f"LeetCode API HTTP {resp.status}; preserving LC section.", file=sys.stderr)
                return None
            payload = json.loads(resp.read().decode("utf-8"))
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        print(f"LeetCode API failed ({exc}); preserving LC section.", file=sys.stderr)
        return None

    data = payload.get("data") or {}
    matched = data.get("matchedUser") or {}
    contest = data.get("userContestRanking") or {}
    ac_list = (matched.get("submitStats") or {}).get("acSubmissionNum") or []
    counts = {item.get("difficulty"): item.get("count") for item in ac_list}
    if not counts.get("All") or not contest.get("rating"):
        return None
    return {
        "badge": (contest.get("badge") or {}).get("name") or "Rated",
        "rating": round(float(contest["rating"])),
        "top_pct": float(contest.get("topPercentage") or 0.0),
        "total": int(counts["All"]),
        "easy": int(counts.get("Easy", 0)),
        "medium": int(counts.get("Medium", 0)),
        "hard": int(counts.get("Hard", 0)),
    }


def render_oss_section(prs: list[dict]) -> str:
    if not prs:
        return f"{OSS_START}\n{OSS_END}"

    lines = [
        OSS_START,
        "",
        "## Open-Source Contributions",
        "",
        "| Repository | Pull Request | Status |",
        "| :--- | :--- | :--- |",
    ]
    for item in prs:
        repo_url = item.get("repository_url", "")
        repo_name = repo_url.split("/repos/")[-1] if "/repos/" in repo_url else repo_url
        number = item.get("number", "")
        title = str(item.get("title", "")).replace("|", "\\|").strip()
        html_url = item.get("html_url", "")
        pr_meta = item.get("pull_request") or {}
        if pr_meta.get("merged_at"):
            status = "Merged"
        elif item.get("state") == "open":
            status = "Open"
        else:
            status = "Closed"
        lines.append(f"| `{repo_name}` | [#{number} {title}]({html_url}) | {status} |")

    lines.append("")
    lines.append(OSS_END)
    return "\n".join(lines)


def render_lc_section(lc: dict) -> str:
    rating_str = f"{lc['rating']:,}"
    line = (
        f"<sub><strong>LeetCode Snapshot:</strong> {lc['badge']} · Rating <strong>{rating_str}</strong> "
        f"· Top <strong>{lc['top_pct']:.2f}%</strong> · <strong>{lc['total']}</strong> Solved "
        f"({lc['easy']} E / {lc['medium']} M / {lc['hard']} H)</sub>"
    )
    return f"{LC_START}\n      {line}\n      {LC_END}"


def replace_block(text: str, start: str, end: str, replacement: str) -> str:
    pat = re.compile(re.escape(start) + r".*?" + re.escape(end), re.DOTALL)
    return pat.sub(replacement, text, count=1) if pat.search(text) else text


def main() -> int:
    if not README_PATH.exists():
        print(f"README not found at {README_PATH}", file=sys.stderr)
        return 1

    original = README_PATH.read_text(encoding="utf-8")
    updated = original

    prs = fetch_external_prs()
    if prs is not None:
        updated = replace_block(updated, OSS_START, OSS_END, render_oss_section(prs))
        print(f"OSS checked: {len(prs)} external PR(s).")

    lc = fetch_leetcode_stats()
    if lc is not None:
        updated = replace_block(updated, LC_START, LC_END, render_lc_section(lc))
        print(
            f"LeetCode checked: {lc['badge']} · {lc['rating']:,} · Top {lc['top_pct']:.2f}% · {lc['total']} solved."
        )

    if updated != original:
        README_PATH.write_text(updated, encoding="utf-8")
        print("README.md updated.")
    else:
        print("README.md already up to date.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
