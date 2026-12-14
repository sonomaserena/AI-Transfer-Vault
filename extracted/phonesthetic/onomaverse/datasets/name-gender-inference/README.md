# Given-Name Gender Inference

The probability that a bearer of each given name is male or female, across all gendered records worldwide — a drop-in dataset for inferring gender from a first name.

🔗 **Full details & related names:** https://onomaverse.com/datasets/name-gender-inference
📦 **Download (full file):** [Releases → `v2026.10`](https://github.com/onomaverse/datasets/releases/tag/v2026.10)
📄 **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — Names data from Onomaverse (https://onomaverse.com/datasets), licensed CC BY 4.0.

**Rows:** 18,204

## Files

| Format | File | Size |
|---|---|---|
| CSV | [`name-gender-inference.csv`](https://github.com/onomaverse/datasets/releases/download/v2026.10/name-gender-inference.csv) | 435 KB |
| JSONL | [`name-gender-inference.jsonl`](https://github.com/onomaverse/datasets/releases/download/v2026.10/name-gender-inference.jsonl) | 1.2 MB |
| PARQUET | [`name-gender-inference.parquet`](https://github.com/onomaverse/datasets/releases/download/v2026.10/name-gender-inference.parquet) | 208 KB |

_A 50-row sample is included in this folder as `name-gender-inference.sample.csv`._

## Columns

| Column | Type | Description |
|---|---|---|
| `name` | string | Given name in its primary (Latin) form. |
| `name_id` | string | Stable Onomaverse identifier. |
| `p_male` | float | Share of gendered records that are male (0–1). |
| `p_female` | float | Share of gendered records that are female (0–1); p_male + p_female = 1. |

## Preview

```csv
name,name_id,p_male,p_female
אבו,-D7-90-D7-91-D7-95-fn,1,0
אביבה,-D7-90-D7-91-D7-99-D7-91-D7-94-fn,0,1
אביב,-D7-90-D7-91-D7-99-D7-91-fn,1,0
אבי,-D7-90-D7-91-D7-99-fn,1,0
אברהם,-D7-90-D7-91-D7-A8-D7-94-D7-9D-fn,1,0
אגם,-D7-90-D7-92-D7-9D-fn,0,1
אדיר,-D7-90-D7-93-D7-99-D7-A8-fn,1,0
אדם,-D7-90-D7-93-D7-9D-fn,1,0
אהרון,-D7-90-D7-94-D7-A8-D7-95-D7-9F-fn,1,0
אופיר,-D7-90-D7-95-D7-A4-D7-99-D7-A8-fn,1,0
```

## Cite

See [`../CITATION.cff`](../CITATION.cff). Names data from Onomaverse (https://onomaverse.com/datasets), licensed CC BY 4.0.
