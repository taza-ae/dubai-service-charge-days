# Why a cheaper service charge can take more rent

Dec 2025 – Nov 2026 · Taza

## Main sample

Multiply the published service-charge share by 365 and divide by 100. The upstream share averages ratios for qualifying building and bedroom-size pairs, weighted by rental contract count. Use that field directly, since dividing two separately averaged yields can give a different result. Input shares are rounded to 0.1 percentage point, so quote whole days. Per-100,000 amounts apply each area share to the same hypothetical annual rent.

Taza, [Dubai net rental yields, 12 months to 30 November 2026](https://taza.ae/research/dubai-net-yields-2026/). Source of the records: [Dubai Land Department open data](https://dubailand.gov.ae/en/open-data/).

## Replication

From the repository root, run these commands with Python 3.9 or later and a current system time zone database. The scripts obtain only the source files they require. Instructions for local copies and supplementary tests are in [analysis/README.md](analysis/README.md).

```sh
python3 build.py --check
python3 analysis/reproduce.py --check
python3 analysis/extra/plot.py --check
```

The main build checks each input against [the pinned checksums](sources.json). Use `--inputs /path/to/parent` with `build.py` to read previously downloaded input repositories. Rebuilding from a later revision requires a new review of the selection and its coverage. The reference outputs include every row, even when the main chart shows only a subset.

## Interpretation

Only the recorded service charge is deducted. Vacancy, maintenance inside the unit, management and financing remain outside this comparison. Building coverage varies. Days express a cost ratio, independent of the payment calendar.

How can the same charge take more days?

A fixed bill claims a larger slice of a lower annual rent. The rate per square foot also ignores the size to which it applies. Even equal rates can therefore imply a different burden.

## Detailed checks

Rebuilding the service charge comparisons · [Calculations, input files and field notes](analysis/README.md) · [Reuse conditions](NOTICE.md)
