# Onomaverse Names Datasets

[![DOI](https://zenodo.org/badge/1269594930.svg)](https://doi.org/10.5281/zenodo.20797446)

Open data on **38,067 names** across **103 countries** and **94 languages**: relative name frequencies, multilingual transliterations, gender inference, a name-equivalence graph, and name-day calendars.

Frequencies are published as shares and ranks, never as head counts: the underlying records are coverage-limited estimates, not a census.

🔗 **Source & full documentation:** https://onomaverse.com/datasets
📦 **Full data files:** attached to each [Release](https://github.com/onomaverse/datasets/releases) (current: `v2026.10`)
📄 **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

> Names data from Onomaverse (https://onomaverse.com/datasets), licensed CC BY 4.0.

## Datasets

Each folder has its own README and a 50-row sample. The full CSV / JSON Lines / Parquet files are Release assets.

| Dataset | Rows | Folder | On the web |
|---|---|---|---|
| **Global Given-Name Frequency** | 53,699 | [`given-name-frequency/`](./given-name-frequency/) | [page](https://onomaverse.com/datasets/given-name-frequency) |
| **Global Surname Frequency** | 41,162 | [`surname-frequency/`](./surname-frequency/) | [page](https://onomaverse.com/datasets/surname-frequency) |
| **Given-Name Gender Inference** | 18,204 | [`name-gender-inference/`](./name-gender-inference/) | [page](https://onomaverse.com/datasets/name-gender-inference) |
| **Multilingual Name Transliterations** | 1,152,728 | [`name-transliterations/`](./name-transliterations/) | [page](https://onomaverse.com/datasets/name-transliterations) |
| **Name Equivalence Graph** | 73,512 | [`name-equivalence/`](./name-equivalence/) | [page](https://onomaverse.com/datasets/name-equivalence) |
| **Name Days Calendar** | 1,720 | [`name-days/`](./name-days/) | [page](https://onomaverse.com/datasets/name-days) |
| **Most Popular Names by Country (2026)** | 15,593 | [`popular-names-by-country-2026/`](./popular-names-by-country-2026/) | [page](https://onomaverse.com/datasets/popular-names-by-country-2026) |

## Quick start

```python
import pandas as pd
df = pd.read_parquet("name-transliterations.parquet")   # downloaded from Releases
```

```sql
-- DuckDB, straight from a Release URL
SELECT * FROM 'given-name-frequency.parquet'
WHERE country_code = 'US' ORDER BY pct_in_country DESC LIMIT 20;
```

## Attribution (required)

Names data from Onomaverse (https://onomaverse.com/datasets), licensed CC BY 4.0. A link back to https://onomaverse.com/datasets satisfies the attribution requirement. See [`CITATION.cff`](./CITATION.cff) for a formal citation.

**Cite via DOI:** https://doi.org/10.5281/zenodo.20797446

These datasets contain **no descriptive prose** (meanings, etymology, biographies). Find that — for every name, in 94 languages — at https://onomaverse.com.
