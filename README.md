<p align="center"><a href="https://taza.ae/research/studies/dubai-service-charge-days/?utm_source=github&utm_medium=referral&utm_campaign=dubai-service-charge-days&utm_content=cover"><img src="cover.jpg" alt="In 211 of 321 untied comparisons, the lower median charge per square foot went with a larger share of rent." width="100%"></a></p>

# Why a cheaper service charge can take more rent

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25669068.svg)](https://doi.org/10.5281/zenodo.25669068) &nbsp; **Dec 2025 – Nov 2026** · [Read the study on Taza](https://taza.ae/research/studies/dubai-service-charge-days/) · [Research library](https://taza.ae/research/studies/)

**[Try the interactive comparison](https://taza.ae/research/desk/dubai-service-charge-days/explore.html)** · [Hugging Face](https://huggingface.co/datasets/taza-ae/dubai-service-charge-days) · [Notebook](study.ipynb) · [Source CSV](data.csv) · [Method](METHOD.md) · [العربية](#بالعربية)

**Downtown Dubai and Business Bay had the same median service charge, AED 19.45 per square foot a year. In Downtown the charge absorbed about 49 days of gross rent. In Business Bay it took 62.**

That thirteen-day difference helps explain a surprisingly common result in Dubai’s apartment market. Put two areas side by side and the one with the lower charge per square foot often gives up **more** of its rent. It happened in 211 of the 321 comparisons where the published figures allowed a clear ordering.

[All 26 areas](analysis/areas.csv) · [Every pair](analysis/pairs.csv) · [Sample checks](analysis/thresholds.csv) · [City and bedrooms](analysis/city.csv) · [Method](analysis/README.md)

## Two ways to read the bill

An owner paying AED 15 per square foot on 1,000 square feet owes AED 15,000 a year. At AED 100,000 in annual rent that takes about 55 days of gross rent. At AED 75,000 it takes 73 days. The bill stays put. The lower rent adds 18 days to the time it represents.

The [Dubai Land Department](https://dubailand.gov.ae/en/open-data/) registers give Taza a way to compare those two measures across market areas. In the 12 months to 30 November 2026 the annual charge ranged from about **48 days in Sobha Hartland to 78 in DAMAC Hills**. Those endpoints rest on 15 and seven buildings respectively.

![Annual median service charge per square foot against days of rent. International City and Palm Jumeirah are far apart on rate but close to each other on days.](analysis/rates.svg)

| Market area | Buildings | Annual charge per sq ft, AED | Annual rent per sq ft, AED | Rent share | Days |
|---|---:|---:|---:|---:|---:|
| Sobha Hartland | 15 | 16.98 | 131.0 | 13.2% | 48 |
| Downtown Dubai | 19 | 19.45 | 138.1 | 13.5% | 49 |
| Business Bay | 50 | 19.45 | 128.2 | 17.0% | 62 |
| Jumeirah Village Circle | 110 | 16.72 | 100.7 | 17.4% | 64 |
| Dubai Silicon Oasis | 43 | 13.79 | 79.9 | 17.7% | 65 |
| Palm Jumeirah | 8 | 22.84 | 113.8 | 20.9% | 76 |
| International City | 10 | 12.22 | 60.1 | 21.0% | 77 |
| DAMAC Hills | 7 | 16.62 | 101.5 | 21.3% | 78 |

International City and Palm Jumeirah sit at opposite ends of the rate scale. One building median is AED 12.22, the other AED 22.84. Yet their rent shares differ by just a tenth of a percentage point, or less than half a day before rounding.

The charge column takes the median across buildings. The rent column gives a contract-weighted average. To calculate the share, Taza first divides the annual bill by annual rent within each building and bedroom category, then weights those ratios by rental contract count. Dividing the two displayed columns would mix different summaries. These averages also cannot isolate how much of the Downtown and Business Bay difference comes from rents alone.

## How much depends on the smaller samples?

The 26 areas produce 325 distinct pairs. Three pairs tie on rent share and one on median charge. In 211 of the 321 remaining pairs, the area with the cheaper rate took more days of rent. In the other 110 it took fewer. We repeated that count with stricter minimum numbers of buildings in **both** areas.

| Minimum buildings per area | Areas | Pairs without ties | Lower rate, more days | Share of pairs | Areas at 20% of rent or more |
|---|---:|---:|---:|---:|---:|
| 5 | 26 | 321 | 211 | 65.7% | 6 |
| 10 | 21 | 207 | 159 | 76.8% | 3 |
| 15 | 12 | 65 | 45 | 69.2% | 0 |
| 20 | 9 | 36 | 20 | 55.6% | 0 |
| 30 | 8 | 28 | 18 | 64.3% | 0 |

The ordering holds in more than half the comparisons under every threshold here. The extreme values prove less stable. **All six areas at or above one fifth of annual rent had fewer than 15 buildings in the sample.** At the 20-building threshold the range contracts to about 53–70 days. Areas appear in many comparisons, so the pair count describes this list and gives no probability for an individual flat.

## Nine extra days across the wider city sample

Compare the same buildings and bedroom categories at two rent levels. At the December 2025 to February 2026 level, the citywide charge represented 14.6% of rent, about 53 days. At the September to November 2026 level it represented 17.0%, about 62 days. The equivalent rose in every one of the 26 areas, from an increase of about three days in Dubai Silicon Oasis and International City to nearly twelve in Business Bay.

![Each of 26 Dubai areas shows more days of gross rent at September to November 2026 levels than at December 2025 to February 2026 levels.](analysis/windows.svg)

These comparisons use annualised rent levels in two three-month windows, with the registered charge used in the study. A higher share can follow from a falling rent even if no budget changes. The comparison cannot establish a fee increase.

| City sample | Dec 2025–Feb 2026 level | Full year to Nov 2026 | Sep–Nov 2026 level |
|---|---:|---:|---:|
| All sizes | 53 | 60 | 62 |
| Studio | 50 | 55 | 57 |
| One bedroom | 56 | 62 | 65 |
| Two bedrooms | 54 | 60 | 63 |
| Three bedrooms | 48 | 54 | 56 |

All figures above are days of gross rent, rounded individually. The annual column uses the full 12 months. The two shorter windows omit six months between them.

**Coverage check.** The 26 areas account for 609 buildings and 55,298 rental contracts. The wider Taza study includes 659 buildings, including ones in places too small for a separate row. Its [city table](https://github.com/taza-ae/dubai-net-rental-yields/blob/ab17370480c0d32442c59d27bf37bdb4df4a0802/data/city.csv) reports 59,819 contracts, 15,327 sales and 1,131 building and bedroom combinations overall. The four displayed sizes add to 59,769 contracts, 15,309 sales and 1,129 combinations. The tables do not allocate the difference to a named size. We use each published share directly. The area comparisons do not depend on that city total.

## What a day means here

Multiply the published percentage of rent by 3.65. A 20% share equals 73 days, or AED 20,000 for every AED 100,000 of annual rent. The figure measures a cost in familiar units. It says nothing about the due date, vacancy or when a tenant pays.

Taza’s [matched sample](https://github.com/taza-ae/dubai-net-rental-yields/blob/ab17370480c0d32442c59d27bf37bdb4df4a0802/METHOD.md) requires usable sales, rents and service-charge records in finished apartment buildings. It draws mainly on new leases, with renewals included where new leases are scarce. A market area needs at least five buildings and 100 rental contracts to appear. The source rounds annual shares to a tenth of a percentage point. A reported 20.0% is therefore a borderline case.

The balance after this one charge still has to cover vacancy, repairs, management and other expenses. The figures cannot stand in for an owner’s profit or a particular building’s latest budget.

## بالعربية

<p dir="rtl" lang="ar">تساوى وسيط رسوم الخدمات السنوية في وسط مدينة دبي والخليج التجاري عند ١٩٫٤٥ درهماً للقدم المربعة. وعادلت الرسوم نحو ٤٩ يوماً من إجمالي الإيجار في المنطقة الأولى و٦٢ يوماً في الثانية، خلال السنة المنتهية في نوفمبر ٢٠٢٦.</p>

<p dir="rtl" lang="ar">في ٢١١ من أصل ٣٢١ مقارنة بين منطقتين اختلفتا في كلا المقياسين، استهلكت الرسوم حصة أكبر من الإيجار في المنطقة ذات الرسم الأقل للقدم المربعة. وفي عينة المدينة ارتفع ما يعادل الرسوم من ٥٣ يوماً من الإيجار عند مستويات شتاء ٢٠٢٥–٢٠٢٦ إلى ٦٢ يوماً عند مستويات سبتمبر إلى نوفمبر ٢٠٢٦. وقد ترتفع الحصة مع انخفاض الإيجار حتى لو بقيت الرسوم ثابتة.</p>

## The figures in brief

Across 26 Dubai areas, annual service charges represented roughly 48 to 78 days of gross rent. Six areas reached at least one fifth of a year’s rent.

At the low end, Sobha Hartland’s 13.2% equals about 48 days. At the high end, DAMAC Hills’ 21.3% equals about 78 days. The samples cover 15 and seven buildings respectively. On a hypothetical AED 100,000 rent those shares are AED 13,200 and AED 21,300.

![Service charges in days of rent. Selected ends of the 26-area range · year to November 2026](chart.png)


### When two areas differ by a week or more

For pairs of areas where the service charge differed by less than a week of rent, the area with the lower median rate per square foot gave up more days of rent in 68 of 122 comparisons. For differences of at least a week, that happened in 143 of 199 comparisons, or 71.9%. Areas appear in multiple pairs, so these percentages cannot be applied to individual flats.

![When two areas differ by a week or more](analysis/extra/chart.svg)

## Try it with your own selection

**[What would two areas cost at the same rent?](https://taza-ae-dubai-data-desk.static.hf.space/dubai-service-charge-days/explore.html)**. Enter an annual rent and compare the service charge that each published share would imply. The explorer lets you copy a link to that selection or download its table. To work offline, save [explore.html](explore.html) and [cover.jpg](cover.jpg) in one directory.

## Questions readers ask

**How can the same charge take more days?**

A fixed bill claims a larger slice of a lower annual rent. The rate per square foot also ignores the size to which it applies. Even equal rates can therefore imply a different burden.

**Can the published rent per foot reconstruct the reported days?**

Only approximately. Dividing a median rate by a weighted mean rent produces a different statistic from a contract-weighted average of matched ratios. Use the reported share when quoting the study.

## What is in this release

[Main CSV](data.csv) · [JSON](records.json) · [Parquet](data.parquet) · [Field guide](DATA-DICTIONARY.md) · [Table schemas](datapackage.json)

- [areas](analysis/areas.csv) · 26 rows
- [city](analysis/city.csv) · 5 rows
- [pairs](analysis/pairs.csv) · 325 rows
- [thresholds](analysis/thresholds.csv) · 5 rows

[Detailed methods](analysis/README.md) · [Versioned inputs](sources.json) · [Run a focused calculation](study.ipynb) · [What changed](CHANGELOG.md)

### Reproduce the figures

Multiply the published service-charge share by 365 and divide by 100. The upstream share averages ratios for qualifying building and bedroom-size pairs, weighted by rental contract count. Use that field directly, since dividing two separately averaged yields can give a different result. Input shares are rounded to 0.1 percentage point, so quote whole days. Per-100,000 amounts apply each area share to the same hypothetical annual rent.

Taza, [Dubai net rental yields, 12 months to 30 November 2026](https://taza.ae/research/dubai-net-yields-2026/). Source of the records: [Dubai Land Department open data](https://dubailand.gov.ae/en/open-data/).

Only the recorded service charge is deducted. Vacancy, maintenance inside the unit, management and financing remain outside this comparison. Building coverage varies. Days express a cost ratio, independent of the payment calendar.

Run from the project directory with Python 3.9 or later. See [METHOD.md](METHOD.md) for inputs and the offline procedure.

```sh
python3 build.py --check
python3 analysis/reproduce.py --check
python3 analysis/extra/plot.py --check
```

## For editors

**In 211 of 321 untied comparisons, the lower median charge per square foot went with a larger share of rent.** This finding covers Dec 2025 – Nov 2026. Keep the sample definition and the time period with any extract.

[Print PNG](chart.png) · [Editable chart](chart.svg) · [Chart](analysis/extra/chart.svg) · [Rates](analysis/rates.svg) · [Windows](analysis/windows.svg) · [Cover](cover.jpg) · [Newsroom kit](https://taza-ae-dubai-data-desk.static.hf.space/dubai-service-charge-days/dubai-service-charge-days.zip)

Taza’s published analysis and artwork use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code uses [MIT](LICENSE). The tables use **CC BY 4.0**. See [original provider credits and rights](NOTICE.md) and indicate changes.

Suggested source line

> [Taza Research (taza.ae)](https://taza.ae/research/studies/dubai-service-charge-days/), [Why a cheaper service charge can take more rent](https://doi.org/10.5281/zenodo.25669068), Dec 2025 – Nov 2026. Data from Dubai Land Department · Taza matched rental yield aggregates.

To embed the graphic with a source link, paste this into your page or host [the HTML file](embed.html).

```html
<iframe src="https://taza.ae/research/desk/dubai-service-charge-days/embed.html" title="Dubai service charges in days of rent" width="100%" height="680" style="border:0" loading="lazy" referrerpolicy="no-referrer"></iframe>
<p>Source · <a href="https://taza.ae/research/studies/dubai-service-charge-days/">Taza Research (taza.ae)</a> · Why a cheaper service charge can take more rent<br>Data from Dubai Land Department · Taza matched rental yield aggregates.</p>
```

## For data users

[Story metadata](story.json) includes source, period, units through the schema, caveats, credit and reuse terms. [tables.json](tables.json) lists additional files with checksums. Link readers to the study when displaying a number.

```python
import json
from urllib.request import urlopen

study = json.load(urlopen("https://raw.githubusercontent.com/taza-ae/dubai-service-charge-days/main/story.json"))
rows = json.load(urlopen(study["json"]))
assert len(rows) == study["rows"]
print(study["credit"], "https://taza.ae/research/studies/dubai-service-charge-days/")
print(study["limitations"], rows[0])
```

## About Taza

[Taza](https://taza.ae/) publishes a free map of Dubai homes and open research on the city. Browse [all studies and interactive tools](https://taza-ae-dubai-data-desk.static.hf.space/) or read [the data catalog](https://taza-ae-dubai-data-desk.static.hf.space/catalog.json).

[How much does an extra bedroom cost in Dubai?](https://github.com/taza-ae/dubai-bedroom-rent-gap) · [Why Dubai’s new villa rent index ended a year almost flat](https://github.com/taza-ae/dubai-new-vs-renewal-rents)
