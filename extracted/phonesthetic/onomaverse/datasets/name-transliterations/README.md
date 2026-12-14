# Multilingual Name Transliterations

Each name rendered in up to 94 languages and scripts — a broad-coverage open transliteration set for NLP, search, and internationalization.

🔗 **Full details & related names:** https://onomaverse.com/datasets/name-transliterations
📦 **Download (full file):** [Releases → `v2026.10`](https://github.com/onomaverse/datasets/releases/tag/v2026.10)
📄 **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — Names data from Onomaverse (https://onomaverse.com/datasets), licensed CC BY 4.0.

**Rows:** 1,152,728

## Files

| Format | File | Size |
|---|---|---|
| CSV | [`name-transliterations.csv`](https://github.com/onomaverse/datasets/releases/download/v2026.10/name-transliterations.csv) | 43.9 MB |
| JSONL | [`name-transliterations.jsonl`](https://github.com/onomaverse/datasets/releases/download/v2026.10/name-transliterations.jsonl) | 115.3 MB |
| PARQUET | [`name-transliterations.parquet`](https://github.com/onomaverse/datasets/releases/download/v2026.10/name-transliterations.parquet) | 3.4 MB |

_A 50-row sample is included in this folder as `name-transliterations.sample.csv`._

## Columns

| Column | Type | Description |
|---|---|---|
| `name_id` | string | Stable Onomaverse identifier. |
| `name` | string | Name in its primary (Latin) form. |
| `type` | string | "forename" or "surname". |
| `lang_code` | string | Locale/language code of the rendering. |
| `localized_form` | string | The name written in that language/script. |

## Preview

```csv
name_id,name,type,lang_code,localized_form
-D7-90-D7-91-D7-99-fn,אבי,forename,en,Avi
-D7-90-D7-91-D7-99-fn,אבי,forename,es,Avi
-D7-90-D7-91-D7-99-fn,אבי,forename,fr,Avi
-D7-90-D7-91-D7-99-fn,אבי,forename,de,Avi
-D7-90-D7-91-D7-99-fn,אבי,forename,pt,Avi
-D7-90-D7-91-D7-99-fn,אבי,forename,it,Avi
-D7-90-D7-91-D7-99-fn,אבי,forename,nl,Avi
-D7-90-D7-91-D7-99-fn,אבי,forename,sv,Avi
-D7-90-D7-91-D7-99-fn,אבי,forename,no,Avi
-D7-90-D7-91-D7-99-fn,אבי,forename,fi,Avi
```

## Cite

See [`../CITATION.cff`](../CITATION.cff). Names data from Onomaverse (https://onomaverse.com/datasets), licensed CC BY 4.0.
