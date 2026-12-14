# Name Equivalence Graph

An edge list linking names to their variants, similar forms, and cross-language equivalents (e.g. John ↔ Juan ↔ Giovanni ↔ Ivan). Useful for record linkage and genealogy.

🔗 **Full details & related names:** https://onomaverse.com/datasets/name-equivalence
📦 **Download (full file):** [Releases → `v2026.10`](https://github.com/onomaverse/datasets/releases/tag/v2026.10)
📄 **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — Names data from Onomaverse (https://onomaverse.com/datasets), licensed CC BY 4.0.

**Rows:** 73,512

## Files

| Format | File | Size |
|---|---|---|
| CSV | [`name-equivalence.csv`](https://github.com/onomaverse/datasets/releases/download/v2026.10/name-equivalence.csv) | 3.5 MB |
| JSONL | [`name-equivalence.jsonl`](https://github.com/onomaverse/datasets/releases/download/v2026.10/name-equivalence.jsonl) | 8.9 MB |
| PARQUET | [`name-equivalence.parquet`](https://github.com/onomaverse/datasets/releases/download/v2026.10/name-equivalence.parquet) | 546 KB |

_A 50-row sample is included in this folder as `name-equivalence.sample.csv`._

## Columns

| Column | Type | Description |
|---|---|---|
| `name_id` | string | Source name identifier. |
| `name` | string | Source name (primary form). |
| `type` | string | "forename" or "surname". |
| `related_id` | string | Linked name identifier. |
| `related_name` | string | Linked name (primary form). |
| `relation` | string | variant | similar | cultural_equivalent. |

## Preview

```csv
name_id,name,type,related_id,related_name,relation
-D7-90-D7-91-D7-99-fn,אבי,forename,abi-fn,Abi,variant
-D7-90-D7-91-D7-99-fn,אבי,forename,avi-fn,Avi,variant
-D7-90-D7-91-D7-99-fn,אבי,forename,-D7-9C-D7-95-D7-99-sn,לוי,similar
-D7-90-D7-91-D7-99-fn,אבי,forename,-D7-90-D7-9C-D7-99-fn,אלי,similar
-D7-90-D7-91-D7-99-fn,אבי,forename,-D7-90-D7-AA-D7-99-fn,אתי,similar
-D7-90-D7-91-D7-99-fn,אבי,forename,-D7-90-D7-95-D7-A8-D7-99-fn,אורי,similar
-D7-90-D7-91-D7-99-fn,אבי,forename,-D7-A9-D7-99-fn,שי,similar
-D7-90-D7-91-D7-99-fn,אבי,forename,-D7-90-D7-9E-D7-99-D7-A8-fn,אמיר,similar
-D7-90-D7-91-D7-A8-D7-94-D7-9D-fn,אברהם,forename,abraham-fn,Abraham,variant
-D7-90-D7-91-D7-A8-D7-94-D7-9D-fn,אברהם,forename,abraham-sn,Abraham,variant
```

## Cite

See [`../CITATION.cff`](../CITATION.cff). Names data from Onomaverse (https://onomaverse.com/datasets), licensed CC BY 4.0.
