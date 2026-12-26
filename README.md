CISA added about 380 software flaws to its list of vulnerabilities known to be exploited by attackers in 2026 so far, twice as many as in 2024. Microsoft products account for about 1 in 5 of all entries. This is every entry in the Known Exploited Vulnerabilities (KEV) catalog of the US Cybersecurity and Infrastructure Security Agency since it began in November 2021, with vendor, product, date added, the deadline for federal agencies to fix it and whether it is known to have been used in ransomware.

Updated daily from CISA's feed (see Upkeep).

## What stands out

- **More each year since 2024.** CISA added 186 entries in 2024, 245 in 2025 and about 380 in 2026 (to 23 December). The higher counts for 2021 and 2022 include older flaws added in bulk: about 290 at launch and several large batches in 2022.
- **A few vendors dominate.** Microsoft has about 400 entries, then Cisco and Apple (about 100 each), Adobe and Google (about 80 each).
- **One in five has been used in ransomware.** CISA marks about 370 entries as known to have been used in ransomware campaigns.
- **Old flaws stay dangerous.** 156 entries have CVE numbers from before 2015, the oldest from 2002.

## Data

### data/known-exploited-vulnerabilities.csv

One row per CVE (about 1,900 rows), newest first: `cve_id`, `vendor`, `product`, `name`, `date_added`, `due_date` (the deadline for US federal civilian agencies, under Binding Operational Directive 22-01 until June 2026 and BOD 26-04 since; a few entries follow emergency directives), `ransomware_use` (known or unknown), `forensic_triage` (yes if agencies must also check for compromise, a requirement added by BOD 26-04 in June 2026), `cwes` (weakness types, separated by semicolons), `description` and `notes` (links to advisories). CISA's `requiredAction` column is left out: it holds a handful of standard instructions (apply updates or mitigations, or stop using the product).

### data/added-per-year.csv

Entries added per year and how many CISA marks as used in ransomware (6 rows, our count).

## Caveats

- **Listed when known to be exploited, not when discovered.** The date added is when CISA had evidence of exploitation, often months or years after the flaw was disclosed.
- **`forensic_triage` starts in June 2026.** Every entry added before 25 June 2026 is "no" because the requirement did not exist yet.
- **Ransomware flags change.** CISA updates `ransomware_use` as it learns more, so counts by year shift; recent entries have had less time to be flagged.
- **Damaged characters in CISA's text.** Two descriptions (CVE-2021-41773 and CVE-2020-4428) have the replacement character � where CISA's own file lost a quotation mark; they are kept as published.

## Source and licence

Source: Cybersecurity and Infrastructure Security Agency, Known Exploited Vulnerabilities Catalog, https://www.cisa.gov/known-exploited-vulnerabilities-catalog (CSV feed https://www.cisa.gov/sites/default/files/csv/known_exploited_vulnerabilities.csv), refreshed daily; `archive/sources.json` gives the catalog version and the date retrieved. `archive/` holds the CSV as downloaded and `sources.json` (URL, size, sha256, catalog version).

Licence: CC0 1.0. CISA distributes the KEV database under Creative Commons CC0 1.0 (https://github.com/cisagov/kev-data/blob/develop/LICENSE); linked third-party pages keep their own terms, and use does not imply endorsement by CISA or DHS. Please credit CISA.

## Upkeep

Living: a GitHub Actions workflow (`.github/workflows/update.yml`) downloads the catalog every day and rebuilds `data/`. When the data changed and passes the data gate it is committed to main. The figures quoted above are refreshed by an agent at the start of each year, when an issue asks for it. The build stops if CISA's columns change or the row count differs from the JSON feed's. To refresh by hand, run `python3 scripts/fetch.py` and `python3 scripts/build.py`.
