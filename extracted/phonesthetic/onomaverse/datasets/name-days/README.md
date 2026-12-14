# Name Days Calendar

Name-day (onomastico / saint-day) dates by name and region. Shipped as CSV and as an importable .ics calendar.

🔗 **Full details & related names:** https://onomaverse.com/datasets/name-days
📦 **Download (full file):** [Releases → `v2026.10`](https://github.com/onomaverse/datasets/releases/tag/v2026.10)
📄 **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — Names data from Onomaverse (https://onomaverse.com/datasets), licensed CC BY 4.0.

**Rows:** 1,720

## Files

| Format | File | Size |
|---|---|---|
| CSV | [`name-days.csv`](https://github.com/onomaverse/datasets/releases/download/v2026.10/name-days.csv) | 140 KB |
| JSONL | [`name-days.jsonl`](https://github.com/onomaverse/datasets/releases/download/v2026.10/name-days.jsonl) | 259 KB |
| PARQUET | [`name-days.parquet`](https://github.com/onomaverse/datasets/releases/download/v2026.10/name-days.parquet) | 43 KB |

_A 50-row sample is included in this folder as `name-days.sample.csv`._

## Columns

| Column | Type | Description |
|---|---|---|
| `name` | string | Given name. |
| `name_id` | string | Stable Onomaverse identifier. |
| `date_mmdd` | string | Date as MM-DD. |
| `label` | string | Human-readable date label. |
| `occasion` | string | Associated feast/occasion, if any. |
| `region` | string | Region(s) observing this name day, if specified. |

## Preview

```csv
name,name_id,date_mmdd,label,occasion,region
אסתר,-D7-90-D7-A1-D7-AA-D7-A8-fn,07-01,July 1,Name day for Esther in several European calendars,
חנה,-D7-97-D7-A0-D7-94-fn,07-26,July 26,Feast of Saints Joachim and Anne in Western Christian calendars,
יוסף,-D7-99-D7-95-D7-A1-D7-A3-fn,03-19,March 19,"Feast of Saint Joseph, husband of the Virgin Mary",
רחל,-D7-A8-D7-97-D7-9C-fn,09-30,September 30,Commemoration of the biblical matriarch Rachel in several Christian calendars,
Aaron,aaron-fn,07-01,July 1,Feast of Saint Aaron of Brittany,Various Christian traditions
Abanoub,abanoub-fn,07-31,July 31,"Martyrdom of Saint Abanoub (Apanoub) of Nehisa, 24 Abib",Coptic Orthodox Church
Abanob,abanwb-fn,07-31,July 31,Commemoration of Saint Abanoub in Coptic tradition,Coptic Orthodox Church
Abel,abel-fn,01-02,January 2,,Poland and Hungary (name-day calendars)
Abigail,abigail-fn,02-11,February 11,Feast of Saint Gobnait (Abigail),Ireland
Adalberto,adalberto-fn,04-23,April 23,Name-day traditions associated with Saint Adalbert lines in European calendars,
```

## Cite

See [`../CITATION.cff`](../CITATION.cff). Names data from Onomaverse (https://onomaverse.com/datasets), licensed CC BY 4.0.
