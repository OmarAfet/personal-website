"""Prints the CoderHub numbers the site shows, as JSON on stdout.

Run it with the coderhub-mcp Python, which has the API client and the login:
    ~/Personal/VSCode/Github/coderhub-mcp/.venv/bin/python -I scripts/stats/coderhub.py
Only solve counts and my own contest rank are printed; the account call also
returns the name and email, and the leaderboard the other players' usernames.
"""

import json
import sys

from coderhub_mcp.api import Client, activity_url

# Contests the site lists. The Security Solutions Challenge (تحدي الحلول الأمنية)
# started 2026-11-01 and has no end date, so its rank can still change: the page
# says "still open" until CoderHub marks it ENDED. "ranked" counts the leaderboard
# rows (players with at least one solve); "registered" counts every sign-up.
ACTIVITIES = (("9987b95c-ff1c-4805-afbb-6543cc17fc68", "Security Solutions Challenge"),)


def activity(c: Client, activity_id: str, name: str) -> dict:
    a = c.activity_info(activity_id).get("activity") or {}
    board = c.activity_leaderboard(activity_id, limit=1)
    me = board["me"] or {}
    return {
        "name": name,
        "start": (a.get("start_at") or "")[:10],
        "open": a.get("open_status") != "ENDED",
        "challenges": a.get("total_challenges"),
        "registered": a.get("number_of_participants"),
        "ranked": board["total"],
        "rank": me.get("rank"),
        "solved": me.get("solved"),
        "url": activity_url(activity_id),
    }


def main() -> None:
    c = Client()
    w = c.whoami()
    json.dump(
        {
            "challenges": w["platform_challenges"],
            "solved": {lang: v["solved"] for lang, v in w["solved"].items()},
            "activities": [activity(c, *a) for a in ACTIVITIES],
        },
        sys.stdout,
        ensure_ascii=False,
        indent=2,
    )


if __name__ == "__main__":
    main()
