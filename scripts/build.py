"""Build data/*.csv from archive/known_exploited_vulnerabilities.csv.
    python3 scripts/build.py        (standard library only)

known-exploited-vulnerabilities.csv keeps one row per CVE with plain column names, sorted by date added
(newest first, as CISA lists them); CISA's requiredAction text (the same instruction to apply vendor
mitigations for almost every entry) is left out. added-per-year.csv counts entries by year added and
by whether CISA knows the flaw was used in ransomware campaigns. Stops if the header changes, a CVE
repeats, or the count differs from the JSON feed's.
"""
import collections, csv, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
A = ROOT / "archive"
HEADER = ["cveID", "vendorProject", "product", "vulnerabilityName", "dateAdded", "shortDescription", "requiredAction",
          "dueDate", "knownRansomwareCampaignUse", "forensicTriage", "notes", "cwes"]
with open(A / "known_exploited_vulnerabilities.csv", encoding="utf-8-sig", newline="") as f:
    r = csv.DictReader(f)
    if r.fieldnames != HEADER:
        raise SystemExit(f"build: header changed: {r.fieldnames}")
    rows = list(r)
ids = [x["cveID"] for x in rows]
if len(set(ids)) != len(ids):
    raise SystemExit("build: a CVE repeats")
count = json.loads((A / "sources.json").read_text()).get("count")
if count is not None and count != len(rows):
    raise SystemExit(f"build: {len(rows)} rows but the feed says {count}")
clean = lambda v: re.sub(r"\s+", " ", v).strip()
rows.sort(key=lambda x: (x["dateAdded"], x["cveID"]), reverse=True)


def write(path, header, out):
    with open(ROOT / "data" / path, "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(out)
    print(f"data/{path}: {len(out)} rows")


write("known-exploited-vulnerabilities.csv",
      ["cve_id", "vendor", "product", "name", "date_added", "due_date", "ransomware_use", "forensic_triage", "cwes", "description", "notes"],
      [[x["cveID"], clean(x["vendorProject"]), clean(x["product"]), clean(x["vulnerabilityName"]), x["dateAdded"], x["dueDate"],
        x["knownRansomwareCampaignUse"].lower(), x["forensicTriage"].lower(), clean(x["cwes"]).replace(", ", "; "),
        clean(x["shortDescription"]), clean(x["notes"])] for x in rows])
by = collections.defaultdict(lambda: [0, 0])
for x in rows:
    y = x["dateAdded"][:4]
    by[y][0] += 1
    by[y][1] += x["knownRansomwareCampaignUse"] == "Known"
write("added-per-year.csv", ["year", "added", "known_ransomware_use"], [[y, *v] for y, v in sorted(by.items())])
