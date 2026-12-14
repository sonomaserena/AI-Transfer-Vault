# Global Given-Name Frequency

The relative frequency of each given (first) name in each country covered: its share of all given-name records there, with the gender(s) the name is recorded under. Shares, not head counts.

🔗 **Full details & related names:** https://onomaverse.com/datasets/given-name-frequency
📦 **Download (full file):** [Releases → `v2026.10`](https://github.com/onomaverse/datasets/releases/tag/v2026.10)
📄 **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — Names data from Onomaverse (https://onomaverse.com/datasets), licensed CC BY 4.0.

**Rows:** 53,699

## Files

| Format | File | Size |
|---|---|---|
| CSV | [`given-name-frequency.csv`](https://github.com/onomaverse/datasets/releases/download/v2026.10/given-name-frequency.csv) | 2.6 MB |
| JSONL | [`given-name-frequency.jsonl`](https://github.com/onomaverse/datasets/releases/download/v2026.10/given-name-frequency.jsonl) | 7.6 MB |
| PARQUET | [`given-name-frequency.parquet`](https://github.com/onomaverse/datasets/releases/download/v2026.10/given-name-frequency.parquet) | 470 KB |

_A 50-row sample is included in this folder as `given-name-frequency.sample.csv`._

## Columns

| Column | Type | Description |
|---|---|---|
| `name` | string | Given name in its primary (Latin) form. |
| `name_id` | string | Stable Onomaverse identifier (slug + "-fn"). |
| `gender` | string | Recorded gender(s), semicolon-separated: M, F, or M;F. |
| `country_code` | string | ISO 3166-1 alpha-2 country code. |
| `country_name` | string | English country name. |
| `pct_in_country` | float | This name's share of all given-name records in the country (0–1). |
| `origin` | string | Short etymological origin label (the only text field). |

## Preview

```csv
name,name_id,gender,country_code,country_name,pct_in_country,origin
אבו,-D7-90-D7-91-D7-95-fn,M,IL,Israel,0.001006,
אבו,-D7-90-D7-91-D7-95-fn,M,PS,Palestine,0.000936,
אביבה,-D7-90-D7-91-D7-99-D7-91-D7-94-fn,F,IL,Israel,0.001019,
אביב,-D7-90-D7-91-D7-99-D7-91-fn,M,IL,Israel,0.000725,
אבי,-D7-90-D7-91-D7-99-fn,M,IL,Israel,0.005006,Hebrew
אבי,-D7-90-D7-91-D7-99-fn,M,PS,Palestine,0.002841,Hebrew
אברהם,-D7-90-D7-91-D7-A8-D7-94-D7-9D-fn,M,IL,Israel,0.001991,Hebrew
אברהם,-D7-90-D7-91-D7-A8-D7-94-D7-9D-fn,M,PS,Palestine,0.001173,Hebrew
אגם,-D7-90-D7-92-D7-9D-fn,F,IL,Israel,0.000568,
אדיר,-D7-90-D7-93-D7-99-D7-A8-fn,M,IL,Israel,0.000578,
```

## Cite

See [`../CITATION.cff`](../CITATION.cff). Names data from Onomaverse (https://onomaverse.com/datasets), licensed CC BY 4.0.
