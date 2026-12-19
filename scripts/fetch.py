"""Download CISA's Known Exploited Vulnerabilities catalog into archive/.
    python3 scripts/fetch.py        (standard library only)

CISA publishes the catalog as CSV and JSON, updated most weekdays. Writes archive/known_exploited_vulnerabilities.csv
(as downloaded) and archive/sources.json (URL, bytes, sha256, date, catalog version from the JSON feed).
Requests carry an identified User-Agent with a project contact; no personal details.
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
CSV_URL = "https://www.cisa.gov/sites/default/files/csv/known_exploited_vulnerabilities.csv"
JSON_URL = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"


def get(url):
    for attempt in range(1, 6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=120) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
            if attempt == 5:
                raise SystemExit(f"fetch: {url}: {e}")
            time.sleep(10 * attempt)


body = get(CSV_URL)
if not body.lstrip(b"\xef\xbb\xbf").startswith(b"cveID,"):
    raise SystemExit("fetch: the CSV no longer starts with the cveID header")
feed = json.loads(get(JSON_URL))
(ARCHIVE / "known_exploited_vulnerabilities.csv").write_bytes(body)
meta = {"retrieved": datetime.date.today().isoformat(), "userAgent": UA, "catalogVersion": feed.get("catalogVersion"),
        "dateReleased": feed.get("dateReleased"), "count": feed.get("count"),
        "files": [{"name": "known_exploited_vulnerabilities.csv", "url": CSV_URL, "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()}]}
(ARCHIVE / "sources.json").write_text(json.dumps(meta, indent=2) + "\n")
print(f"{CSV_URL}: {len(body)} bytes, catalog {feed.get('catalogVersion')}, {feed.get('count')} entries")
