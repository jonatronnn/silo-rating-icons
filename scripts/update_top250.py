"""Writes data/imdb-top250.json: IMDb Top 250 movie and TV ranks by IMDb id.

The ranks come from public MDBList lists that mirror IMDb's charts. The
userscript reads the file from raw.githubusercontent.com, which allows
cross-origin requests, so it needs no extra Tampermonkey permission.
"""
import json
import sys
import urllib.request
from datetime import datetime, timezone

LISTS = {
    "movie": "https://mdblist.com/lists/snoak/imdb-top-250-movies/json",
    "show": "https://mdblist.com/lists/snoak/imdb-top-250-shows/json",
}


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


def main(path):
    data = {"updated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
    for kind, url in LISTS.items():
        found = ranks(fetch(url))
        if len(found) < 200:
            sys.exit(f"{kind}: only {len(found)} titles, keeping the old file")
        data[kind] = found
    with open(path, "w") as f:
        json.dump(data, f, separators=(",", ":"), sort_keys=True)
        f.write("\n")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "data/imdb-top250.json")
