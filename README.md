# XML Modular Documentation Template + Reusable Snippets

A demo project showing a **structured authoring** approach (DITA-like mindset) using XML templates and reusable snippet blocks.
Includes scripts to estimate **content reuse** and to compute a demo **update-time reduction** from sample logs.

> The included datasets are **demo data** designed to show:
> - **20–35%** content reuse (portfolio estimate)
> - **30–60%** faster updates for repeated sections

## Structure
- `xml/templates/` — concept / task / reference templates
- `xml/snippets/` — reusable blocks (warnings, prereqs, parameter tables, notes)
- `xml/topics/` — example topics referencing snippets
- `scripts/` — builder + metrics scripts
- `data/` — update speed time log

## Run
```bash
python scripts/reuse_metrics.py
python scripts/update_speed_metrics.py --data data/update_time_log_sample.csv
python scripts/build_merge.py
```
