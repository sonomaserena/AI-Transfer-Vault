# Global Surname Frequency

The relative frequency of each surname (last name) in each country covered: its share of all surname records there. Shares, not head counts.

🔗 **Full details & related names:** https://onomaverse.com/datasets/surname-frequency
📦 **Download (full file):** [Releases → `v2026.10`](https://github.com/onomaverse/datasets/releases/tag/v2026.10)
📄 **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — Names data from Onomaverse (https://onomaverse.com/datasets), licensed CC BY 4.0.

**Rows:** 41,162

## Files

| Format | File | Size |
|---|---|---|
| CSV | [`surname-frequency.csv`](https://github.com/onomaverse/datasets/releases/download/v2026.10/surname-frequency.csv) | 1.9 MB |
| JSONL | [`surname-frequency.jsonl`](https://github.com/onomaverse/datasets/releases/download/v2026.10/surname-frequency.jsonl) | 5.3 MB |
| PARQUET | [`surname-frequency.parquet`](https://github.com/onomaverse/datasets/releases/download/v2026.10/surname-frequency.parquet) | 413 KB |

_A 50-row sample is included in this folder as `surname-frequency.sample.csv`._

## Columns

| Column | Type | Description |
|---|---|---|
| `name` | string | Surname in its primary (Latin) form. |
| `name_id` | string | Stable Onomaverse identifier (slug + "-sn"). |
| `country_code` | string | ISO 3166-1 alpha-2 country code. |
| `country_name` | string | English country name. |
| `pct_in_country` | float | This surname's share of all surname records in the country (0–1). |
| `origin` | string | Short etymological origin label (the only text field). |

## Preview

```csv
name,name_id,country_code,country_name,pct_in_country,origin
אברהם,-D7-90-D7-91-D7-A8-D7-94-D7-9D-sn,IL,Israel,0.010945,
אדרי,-D7-90-D7-93-D7-A8-D7-99-sn,IL,Israel,0.008311,
אוחיון,-D7-90-D7-95-D7-97-D7-99-D7-95-D7-9F-sn,IL,Israel,0.009184,
אוחנה,-D7-90-D7-95-D7-97-D7-A0-D7-94-sn,IL,Israel,0.007511,
אזולאי,-D7-90-D7-96-D7-95-D7-9C-D7-90-D7-99-sn,IL,Israel,0.01019,
אליהו,-D7-90-D7-9C-D7-99-D7-94-D7-95-sn,IL,Israel,0.003204,
ביטון,-D7-91-D7-99-D7-98-D7-95-D7-9F-sn,IL,Israel,0.017386,Sephardi Jewish (North African Hebrew surname tradition)
ביטון,-D7-91-D7-99-D7-98-D7-95-D7-9F-sn,PS,Palestine,0.005597,Sephardi Jewish (North African Hebrew surname tradition)
בן דוד,-D7-91-D7-9F-20-D7-93-D7-95-D7-93-sn,IL,Israel,0.00679,
גבאי,-D7-92-D7-91-D7-90-D7-99-sn,IL,Israel,0.007129,
```

## Cite

See [`../CITATION.cff`](../CITATION.cff). Names data from Onomaverse (https://onomaverse.com/datasets), licensed CC BY 4.0.
