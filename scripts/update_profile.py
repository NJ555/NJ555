"""Update the <!-- START_OSS --> ... <!-- END_OSS --> block in README.md with
verified external Pull Requests authored by NJ555.

Uses Python standard library only (zero third-party dependencies).
Preserves existing README content if the GitHub API fails or rate-limits.
"""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

USERNAME = "NJ555"
API_URL = f"https://api.github.com/search/issues?q=author:{USERNAME}+type:pr+-user:{USERNAME}&sort=updated&order=desc&per_page=10"
README_PATH = Path(__file__).resolve().parent.parent / "README.md"
START_MARKER = "<!-- START_OSS -->"
END_MARKER = "<!-- END_OSS -->"


def fetch_external_prs() -> list[dict] | None:
    headers = {
        "User-Agent": f"{USERNAME}-profile-updater",
        "Accept": "application/vnd.github+json",
    }
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if token:
        headers["Authorization"] = f"Bearer {token}"

    req = urllib.request.Request(API_URL, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            if resp.status != 200:
                print(f"GitHub API returned HTTP {resp.status}; preserving existing README.", file=sys.stderr)
                return None
            payload = json.loads(resp.read().decode("utf-8"))
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        print(f"GitHub API request failed ({exc}); preserving existing README.", file=sys.stderr)
        return None

    items = payload.get("items")
    if not isinstance(items, list):
        return None
    return items


def render_oss_section(prs: list[dict]) -> str:
    if not prs:
        return f"{START_MARKER}\n{END_MARKER}"

    lines = [
        START_MARKER,
        "",
        "## Open-Source Engineering",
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
    lines.append(END_MARKER)
    return "\n".join(lines)


def main() -> int:
    if not README_PATH.exists():
        print(f"README not found at {README_PATH}", file=sys.stderr)
        return 1

    original = README_PATH.read_text(encoding="utf-8")
    pattern = re.compile(
        re.escape(START_MARKER) + r".*?" + re.escape(END_MARKER),
        re.DOTALL,
    )
    if not pattern.search(original):
        print("OSS markers not found in README.md; skipping.", file=sys.stderr)
        return 0

    prs = fetch_external_prs()
    if prs is None:
        return 0

    replacement = render_oss_section(prs)
    updated = pattern.sub(replacement, original, count=1)

    if updated != original:
        README_PATH.write_text(updated, encoding="utf-8")
        print(f"Updated README.md with {len(prs)} verified external PR(s).")
    else:
        print(f"README.md already up to date ({len(prs)} external PR(s)).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
