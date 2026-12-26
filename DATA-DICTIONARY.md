# Table guide

Each of the 26 rows in [data.csv](data.csv) corresponds to the same object in [records.json](records.json). UTF-8, decimal point, comma separator. Empty cells represent unavailable values. Percentages are in units of 1%, so 12 means 12%. Percentage-point differences compare two rates.

| Field | Meaning |
| --- | --- |
| `area` | Taza market area |
| `buildings` | Sample buildings |
| `contracts` | Rental contracts |
| `rent_share_pct` | Weighted annual service charge as % of rent |
| `rent_days` | Equivalent rent days on a 365-day year |
| `remaining_days` | Days after service charge only |
| `per_100k_aed` | AED charge per AED 100,000 annual rent |
| `gross_yield_pct` | Gross yield, % |
| `after_charge_yield_pct` | Yield after service charge only, % |

## Supplementary files

[Definitions and denominators](analysis/README.md) · [Machine-readable inventory](tables.json)

### [areas](analysis/areas.csv) · 26 rows

`area`, `buildings`, `contracts`, `median_charge_aed_sqft`, `weighted_rent_aed_sqft`, `rent_share_pct`, `annual_days`, `winter_days`, `autumn_days`, `change_days`

### [city](analysis/city.csv) · 5 rows

`scope`, `buildings`, `contracts`, `sales`, `pairs`, `winter_days`, `annual_days`, `autumn_days`

### [pairs](analysis/pairs.csv) · 325 rows

`fewer_days_or_tied`, `more_days_or_tied`, `days_apart`, `second_minus_first_charge_aed_sqft`, `comparison`

### [thresholds](analysis/thresholds.csv) · 5 rows

`min_buildings`, `areas`, `pairs`, `ties`, `comparable`, `opposite`, `opposite_pct`, `at_least_20_pct`, `min_days`, `max_days`, `median_change_days`
