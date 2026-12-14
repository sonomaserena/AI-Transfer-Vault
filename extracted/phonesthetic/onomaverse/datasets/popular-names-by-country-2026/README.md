# Most Popular Names by Country (2026)

The top 100 given names and top 100 surnames in each country, ranked by in-country share. A compact, press-friendly slice refreshed annually.

🔗 **Full details & related names:** https://onomaverse.com/datasets/popular-names-by-country-2026
📦 **Download (full file):** [Releases → `v2026.10`](https://github.com/onomaverse/datasets/releases/tag/v2026.10)
📄 **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — Names data from Onomaverse (https://onomaverse.com/datasets), licensed CC BY 4.0.

**Rows:** 15,593

## Files

| Format | File | Size |
|---|---|---|
| CSV | [`popular-names-by-country-2026.csv`](https://github.com/onomaverse/datasets/releases/download/v2026.10/popular-names-by-country-2026.csv) | 782 KB |
| JSONL | [`popular-names-by-country-2026.jsonl`](https://github.com/onomaverse/datasets/releases/download/v2026.10/popular-names-by-country-2026.jsonl) | 2.3 MB |
| PARQUET | [`popular-names-by-country-2026.parquet`](https://github.com/onomaverse/datasets/releases/download/v2026.10/popular-names-by-country-2026.parquet) | 193 KB |

_A 50-row sample is included in this folder as `popular-names-by-country-2026.sample.csv`._

## Columns

| Column | Type | Description |
|---|---|---|
| `country_code` | string | ISO 3166-1 alpha-2 country code. |
| `country_name` | string | English country name. |
| `type` | string | "forename" or "surname". |
| `rank` | integer | Rank within the country and type (1 = most common). |
| `name` | string | Name in its primary form. |
| `name_id` | string | Stable Onomaverse identifier. |
| `gender` | string | Recorded gender(s), semicolon-separated. |
| `pct_in_country` | float | This name's share of all records of its type in the country (0–1). |

## Preview

```csv
country_code,country_name,type,rank,name,name_id,gender,pct_in_country
AE,United Arab Emirates,forename,1,Mohamed,mohamed-fn,M,0.09687
AE,United Arab Emirates,forename,2,Md,md-fn,M;F,0.049067
AE,United Arab Emirates,forename,3,Muhammad,muhammad-fn,M,0.030286
AE,United Arab Emirates,forename,4,Ahmed,ahmed-fn,M,0.022129
AE,United Arab Emirates,forename,5,Mohammed,mohammed-fn,M,0.018972
AE,United Arab Emirates,forename,6,Abdul,abdul-fn,M,0.017364
AE,United Arab Emirates,forename,7,Ali,ali-fn,M,0.015159
AE,United Arab Emirates,forename,8,Mohammad,mohammad-fn,M,0.014173
AE,United Arab Emirates,forename,9,محمد,mhmd-fn,M,0.009034
AE,United Arab Emirates,forename,10,Omar,omar-fn,M,0.006775
```

## Cite

See [`../CITATION.cff`](../CITATION.cff). Names data from Onomaverse (https://onomaverse.com/datasets), licensed CC BY 4.0.
