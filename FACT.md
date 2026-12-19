# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv, collections
r=list(csv.DictReader(open('data/known-exploited-vulnerabilities.csv',newline='')))
print(len(r), sorted(collections.Counter(x['date_added'][:4] for x in r).items()), collections.Counter(x['date_added'] for x in r).most_common(1))
print(collections.Counter(x['vendor'] for x in r).most_common(5), collections.Counter(x['ransomware_use'] for x in r))
print(sum(int(x['cve_id'].split('-')[1])<2015 for x in r), min(x['cve_id'].split('-')[1] for x in r))
PY
```

Expected: 1,861 entries; added 2021 311, 2022 555, 2023 187, 2024 186, 2025 245, 2026 377 (to 18 Dec); 287 still listed from 2021-11-03 (CISA's BOD 22-01 fact sheet: about 290 at launch). Microsoft 396 (21.3%), Cisco 106, Apple 98, Adobe 84, Google 78. Ransomware known 366. Pre-2015 CVE numbers 156, oldest 2002.
