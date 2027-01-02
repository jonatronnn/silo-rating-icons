"""Writes data/imdb-top250.json: IMDb Top 250 movie and TV ranks by IMDb id.

The ranks come from public MDBList lists that mirror IMDb's charts. The
userscript reads the file from raw.githubusercontent.com, which allows
cross-origin requests, so it needs no extra Tampermonkey permission.
"""
import json
import sys
import urllib.request
from datetime import datetime, timezone

# Tried in order; the next list is used when one is down, empty or too short.
LISTS = {
    "movie": [
        "https://mdblist.com/lists/snoak/imdb-top-250-movies/json",
        "https://mdblist.com/lists/sam44441/imdb-top-250-movies/json",
    ],
    "show": [
        "https://mdblist.com/lists/snoak/imdb-top-250-shows/json",
        "https://mdblist.com/lists/sam44441/imdb-top-250-tv-shows/json",
    ],
}
MIN_TITLES = 200


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "silo-rating-icons-top250/1.0"})
    with urllib.request.urlopen(req, timeout=60) as res:
        return json.load(res)


def ranks(items):
    out = {}
    for item in sorted(items, key=lambda i: i.get("rank") or 0):
        imdb = item.get("imdb_id")
        if imdb and imdb.startswith("tt") and imdb not in out:
            out[imdb] = len(out) + 1
    return out


def chart(kind):
    """Ranks from the first list that works, or None when none of them does."""
    for url in LISTS[kind]:
        try:
            found = ranks(fetch(url))
        except (OSError, ValueError) as err:
            print(f"::warning::{kind}: {url} failed: {err}")
            continue
        if len(found) >= MIN_TITLES:
            print(f"{kind}: {len(found)} titles from {url}")
            return found
        print(f"::warning::{kind}: {url} has only {len(found)} titles")
    return None


def main(path):
    try:
        with open(path) as f:
            data = json.load(f)
    except FileNotFoundError:
        data = {}
    missing = []
    for kind in LISTS:
        found = chart(kind)
        if found:
            data[kind] = found
        else:
            missing.append(kind)
    # A chart with no working list keeps its old ranks. The other one is still
    # saved, and the run fails at the end so the problem gets noticed.
    if len(missing) < len(LISTS):
        data["updated"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        with open(path, "w") as f:
            json.dump(data, f, separators=(",", ":"), sort_keys=True)
            f.write("\n")
    if missing:
        sys.exit(f"No working list for: {', '.join(missing)}. Kept the old ranks.")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "data/imdb-top250.json")
