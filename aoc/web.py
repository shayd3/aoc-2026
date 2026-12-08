"""Download inputs (and the first example) from adventofcode.com.

Auth uses your session cookie, read from $AOC_SESSION or a `.aoc-session` file
in the repo root (gitignored). Inputs are cached in inputs/ and never re-fetched.
"""

from __future__ import annotations

import datetime as dt
import html
import os
import re
import urllib.error
import urllib.request
from zoneinfo import ZoneInfo

from aoc.config import ROOT, YEAR

SESSION_FILE = ROOT / ".aoc-session"
# AoC asks automated tools to identify themselves; put your own contact in
# AOC_USER_AGENT if you like (e.g. "github.com/you/aoc2026 by you@example.com").
USER_AGENT = os.environ.get("AOC_USER_AGENT", "advent-of-code-2026 personal runner (python urllib)")
EASTERN = ZoneInfo("America/New_York")


class FetchError(Exception):
    pass


def session_token() -> str | None:
    token = os.environ.get("AOC_SESSION")
    if not token and SESSION_FILE.exists():
        token = SESSION_FILE.read_text().strip()
    return token or None


def unlock_time(day: int) -> dt.datetime:
    return dt.datetime(YEAR, 12, day, tzinfo=EASTERN)


def _get(day: int, suffix: str, token: str) -> str:
    unlock = unlock_time(day)
    if dt.datetime.now(EASTERN) < unlock:
        raise FetchError(f"day {day} isn't unlocked until {unlock:%b %d %H:%M %Z}")
    req = urllib.request.Request(
        f"https://adventofcode.com/{YEAR}/day/{day}{suffix}",
        headers={"Cookie": f"session={token}", "User-Agent": USER_AGENT},
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return resp.read().decode()
    except urllib.error.HTTPError as e:
        if e.code == 404:
            raise FetchError("404: puzzle not found (not unlocked yet?)") from None
        if e.code in (400, 500):
            raise FetchError(f"{e.code}: session cookie looks invalid or expired") from None
        raise FetchError(f"HTTP {e.code} from adventofcode.com") from None
    except urllib.error.URLError as e:
        raise FetchError(f"network error: {e.reason}") from None


def fetch_input(day: int, token: str) -> str:
    return _get(day, "/input", token)


def fetch_example(day: int, token: str) -> str | None:
    """Best guess at the example: the first <pre><code> block on the puzzle page."""
    page = _get(day, "", token)
    m = re.search(r"<pre><code>(.*?)</code></pre>", page, re.DOTALL)
    if not m:
        return None
    return html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).rstrip("\n")
