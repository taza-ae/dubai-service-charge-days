[![How many days of rent cover the annual service charge in 26 areas?](cover.jpg)](https://taza.ae/)

# Dubai service charges in days of rent

**Across 26 Dubai areas, annual service charges represented roughly 48 to 78 days of gross rent. Six areas reached at least one fifth of a year’s rent.**

At the low end, Sobha Hartland’s 13.2% equals about 48 days. At the high end, DAMAC Hills’ 21.3% equals about 78 days. The samples cover 15 and seven buildings respectively. On a hypothetical AED 100,000 rent those shares are AED 13,200 and AED 21,300.

[Download CSV](https://raw.githubusercontent.com/taza-ae/dubai-service-charge-days/v1.0.0/data.csv) · [JSON](https://raw.githubusercontent.com/taza-ae/dubai-service-charge-days/v1.0.0/records.json) · [Story and credit](story.json) · [Data dictionary](datapackage.json) · [Taza Data Desk](https://taza-ae-dubai-data-desk.static.hf.space/)

![Service charges in days of rent. Selected ends of the 26-area range · year to November 2026. Three areas at each end. The figures exclude all other expenses.](chart.png)

> Only the recorded service charge is deducted. Vacancy, maintenance inside the unit, management and financing remain outside this comparison. Building coverage varies. Days express a cost ratio, independent of the payment calendar.

## بالعربية

<p dir="rtl" lang="ar">تعادل رسوم الخدمات السنوية ما بين ٤٨ و٧٨ يوماً تقريباً من إجمالي الإيجار في عينة من ٢٦ منطقة في دبي.</p>

## Method

**Dec 2025 – Nov 2026 · 26 rows**

Multiply the published service-charge share by 365 and divide by 100. The upstream share averages ratios for qualifying building and bedroom-size pairs, weighted by rental contract count. Use that field directly, since dividing two separately averaged yields can give a different result. Input shares are rounded to 0.1 percentage point, so quote whole days. Per-100,000 amounts apply each area share to the same hypothetical annual rent.

Taza, [Dubai net rental yields, 12 months to 30 November 2026](https://taza.ae/research/dubai-net-yields-2026/). Source of the records: [Dubai Land Department open data](https://dubailand.gov.ae/en/open-data/).

### Reproduce the numbers

Run `python3 build.py --check` in the release directory with Python 3.9 or later. The script downloads the public files in [sources.json](sources.json), verifies each SHA-256 and compares both output files byte for byte. Omit `--check` to regenerate them. For an offline rebuild, use `--inputs /path/to/parent` with the named upstream repositories at the specified revisions inside that folder.

## For editors and developers

[Print PNG](chart.png) · [Editable SVG](chart.svg) · [Cover](cover.jpg) · [Live chart](https://taza-ae-dubai-data-desk.static.hf.space/dubai-service-charge-days/embed.html) · [Standalone HTML](embed.html)

Taza’s derived tables are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit Taza and the upstream data sources and indicate changes. Taza’s original text and artwork are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [credits and terms](NOTICE.md) before reuse. Please place a visible source link next to the figures.

> [Taza](https://taza.ae/) · [Dubai service charges in days of rent](https://github.com/taza-ae/dubai-service-charge-days) · Dubai Land Department · Taza matched rental yield aggregates

Embed the chart on a site or host the single script-free HTML file yourself.

```html
<iframe src="https://taza-ae-dubai-data-desk.static.hf.space/dubai-service-charge-days/embed.html" title="Dubai service charges in days of rent" width="100%" height="680" style="border:0" loading="lazy"></iframe>
```

For a fixed edition, read [story.json](https://raw.githubusercontent.com/taza-ae/dubai-service-charge-days/v1.0.0/story.json) first. It includes coverage, units through the schema link, source URLs, limitations and credit. Keep those fields with the records. CSV blanks correspond to JSON null.

```python
import json
from urllib.request import urlopen

story = json.load(urlopen("https://raw.githubusercontent.com/taza-ae/dubai-service-charge-days/v1.0.0/story.json"))
rows = json.load(urlopen(story["json"]))
assert len(rows) == story["rows"]
print(story["credit"], story["limitations"], rows[0])
```
