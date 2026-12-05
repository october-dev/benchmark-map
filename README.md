# benchmark-map

Agent skill & offline CLI (Claude Code, Codex, Grok, Antigravity, Cursor, October, and any agent with a shell): **map any kind of data** — accounting, healthcare, code, legal, design, logistics, construction, cars, trucks, cranes, manufacturing, or exports from October's `measure-*` tools — directly onto **[Mercor's Benchmark Map of the US Economy](https://www.mercor.com/research/labor-index/benchmark-map/)** down to every **innermost O\*NET 30.0 leaf task**.

- **100% offline:** ships with the complete verified 3-level snapshot (`22` job families → `923` occupations → all `18,797` innermost leaf tasks → all `29` benchmarks) in a 659 KB gzipped JSON file.
- **Zero dependencies:** pure Python 3.11+ standard library.
- **Privacy-preserving:** read-only; never uploads data or emits file paths/PII.
- **Plug-and-play with October `measure-*`:** ingests `measure.json` directly from [`measure-data`](https://github.com/october-dev/measure-data), [`measure-code`](https://github.com/october-dev/measure-code), [`measure-disk`](https://github.com/october-dev/measure-disk), [`measure-art`](https://github.com/october-dev/measure-art), [`measure-studio`](https://github.com/october-dev/measure-studio), and [`measure-machine`](https://github.com/october-dev/measure-machine).

> **Attribution & non-affiliation:** Source coverage counts and benchmark index come from [Mercor's US Benchmark Map](https://www.mercor.com/research/labor-index/benchmark-map/) and the US Department of Labor O\*NET 30.0 taxonomy. `october-dev/benchmark-map` is an independent open-source tool by [October](https://github.com/october-dev) and is **not** affiliated with or endorsed by Mercor.

---

## Snapshot headline (verified 100% against Mercor's published map)

| Metric | Benchmark Index (29 benchmarks) | APEX only |
|---|---:|---:|
| **Job families covered (≥1 covered occ)** | **16 / 22** *(6 families have 0)* | 8 / 22 |
| **Occupations covered (≥5 prompts on ≥1 task)** | **208 / 923** (`22.5%`) | 34 / 923 (`3.7%`) |
| **Occupations with any prompt (≥1 prompt)** | **444 / 923** (`48.1%`) | 109 / 923 (`11.8%`) |
| **Innermost leaf tasks covered (≥5 prompts)** | **924 / 18,797** (`4.9%`) | 101 / 18,797 (`0.5%`) |
| **Innermost leaf tasks with ≥1 prompt** | **2,761 / 18,797** (`14.7%`) | 396 / 18,797 (`2.1%`) |
| **US working hours with little/no coverage** | **~90%** | — |

---

## Quick start

### 1. Map any dataset by description

```bash
# Accounting & audit data
python3 scripts/benchmark_map.py map \
  --label "accounting-erp" \
  --describe "QuickBooks AP/AR ledgers, GAAP monthly close spreadsheets, audit workpapers, tax filings" \
  --out ./out/accounting

# Healthcare / clinical data
python3 scripts/benchmark_map.py map \
  --label "hospital-icu" \
  --describe "ICU nursing shift handoff notes, EHR medication charting, bedside vitals, radiology DICOM" \
  --out ./out/healthcare

# Software / code data
python3 scripts/benchmark_map.py map \
  --label "backend-codebase" \
  --describe "Python and TypeScript microservices, GitHub PR reviews, Kubernetes configs, Jira bug tickets" \
  --out ./out/code

# Physical machine / car & crane telemetry
python3 scripts/benchmark_map.py map \
  --label "cars-and-cranes" \
  --describe "OBD-II and J1939 CAN bus fault telemetry from cars, trucks and tower cranes with mechanic work orders" \
  --out ./out/machines
```

### 2. Map directly from an October `measure-*` output or local folder

```bash
python3 scripts/benchmark_map.py map \
  --label "fleet-audit" \
  --measure-json ../measure-machine/audit-out/measure.json \
  --out ./out/fleet \
  --emit-llm-packet
```

### 3. Drill down to the innermost leaf nodes of any box on the map

```bash
# Full 22-family coverage overview sorted by biggest gap
python3 scripts/benchmark_map.py overview --sort gap

# All 6 zero-coverage job families
python3 scripts/benchmark_map.py overview --only-uncovered

# Open a job family -> see every occupation
python3 scripts/benchmark_map.py drill --family "Construction"

# Open an occupation -> see EVERY innermost leaf O*NET task + exact prompt counts
python3 scripts/benchmark_map.py drill --soc 13-2011.00   # Accountants and Auditors
python3 scripts/benchmark_map.py drill --soc 49-3023.00   # Automotive Service Technicians
python3 scripts/benchmark_map.py drill --soc 53-7021.00   # Crane and Tower Operators

# Filter all 29 benchmarks
python3 scripts/benchmark_map.py benchmarks --grading Programmatic
```

---

## All 22 O\*NET 30.0 job families (embedded coverage snapshot)

| Job family | Occupations covered (≥5) | Tasks covered (≥5) | Tasks with ≥1 prompt |
|---|---:|---:|---:|
| Computer and Mathematical | 29 / 36 (`80.6%`) | 173 / 770 (`22.5%`) | 397 / 770 |
| Community and Social Service | 10 / 14 (`71.4%`) | 41 / 292 (`14.0%`) | 93 / 292 |
| Legal | 5 / 7 (`71.4%`) | 33 / 123 (`26.8%`) | 59 / 123 |
| Business and Financial Operations | 33 / 48 (`68.8%`) | 211 / 994 (`21.2%`) | 450 / 994 |
| Office and Administrative Support | 21 / 51 (`41.2%`) | 83 / 971 (`8.5%`) | 251 / 971 |
| Management | 21 / 56 (`37.5%`) | 74 / 1,214 (`6.1%`) | 298 / 1,214 |
| Architecture and Engineering | 19 / 56 (`33.9%`) | 56 / 1,245 (`4.5%`) | 219 / 1,245 |
| Arts, Design, Entertainment, Sports, and Media | 13 / 40 (`32.5%`) | 56 / 806 (`6.9%`) | 170 / 806 |
| Sales and Related | 6 / 22 (`27.3%`) | 28 / 425 (`6.6%`) | 107 / 425 |
| Life, Physical, and Social Science | 15 / 60 (`25.0%`) | 53 / 1,227 (`4.3%`) | 180 / 1,227 |
| Educational Instruction and Library | 9 / 62 (`14.5%`) | 33 / 1,636 (`2.0%`) | 119 / 1,636 |
| Installation, Maintenance, and Repair | 7 / 50 (`14.0%`) | 14 / 1,008 (`1.4%`) | 60 / 1,008 |
| Healthcare Practitioners and Technical | 12 / 89 (`13.5%`) | 57 / 1,722 (`3.3%`) | 290 / 1,722 |
| Production | 5 / 107 (`4.7%`) | 8 / 2,117 (`0.4%`) | 44 / 2,117 |
| Construction and Extraction | 2 / 61 (`3.3%`) | 3 / 1,141 (`0.3%`) | 6 / 1,141 |
| Transportation and Material Moving | 1 / 52 (`1.9%`) | 1 / 917 (`0.1%`) | 21 / 917 |
| Personal Care and Service | **0 / 31** (`0.0%`) | **0 / 617** | 22 / 617 |
| Protective Service | **0 / 26** (`0.0%`) | **0 / 522** | 18 / 522 |
| Healthcare Support | **0 / 19** (`0.0%`) | **0 / 343** | **0 / 343** |
| Food Preparation and Serving Related | **0 / 16** (`0.0%`) | **0 / 319** | 7 / 319 |
| Farming, Fishing, and Forestry | **0 / 12** (`0.0%`) | **0 / 220** | **0 / 220** |
| Building and Grounds Cleaning and Maintenance | **0 / 8** (`0.0%`) | **0 / 168** | 3 / 168 |

---

## Output artifacts (`--out <dir>`)

1. **`benchmark_map_report.md`** — Executive + AI-lab dossier with Whitespace Verdict (`GREENFIELD WHITESPACE` / `HIGH-GAP` / `MIXED COVERAGE` / `CROWDED`), matched O\*NET families, matched SOC occupations, uncovered vs. covered innermost leaf tasks, and competing benchmarks from Mercor's 29-index.
2. **`benchmark_map_result.json`** — Machine-readable contract JSON for pipelines and agents.
3. **`mapped_leaf_tasks.csv`** — Flat table of every mapped innermost O\*NET leaf task with SOC, family, exact prompt counts, and coverage status.
4. **`llm_mapping_packet.json`** *(optional, `--emit-llm-packet`)* — Candidate occupations and leaf tasks formatted for Mercor/Wang et al. second-pass agentic verification.

## Refreshing the snapshot

When Mercor expands its Benchmark Index beyond the initial 29 benchmarks, regenerate `data/mercor_benchmark_map.json.gz` cleanly:

```bash
python3 scripts/refresh_snapshot.py
```

## Run tests

```bash
python3 -m unittest discover -s tests -v
```

## License

MIT © [October](https://github.com/october-dev)
