---
name: benchmark-map
description: >-
  Map any dataset, company workflow, or October measure-* export (accounting, healthcare, code,
  legal, design, logistics, construction, cars, cranes, manufacturing, etc.) onto Mercor's
  Benchmark Map of the US Economy (22 O*NET 30.0 job families -> 923 occupations -> all 18,797
  innermost leaf tasks -> all 29 benchmarks). Works 100% offline from the complete embedded
  leaf-level snapshot, reports exact coverage vs. zero-coverage whitespace (at both >=5 and >=1
  prompts, plus APEX-only), identifies competing benchmarks, and optionally emits a structured
  Mercor/Wang et al. candidate packet for agentic second-pass verification. Use when asked to
  "map my data to Mercor's benchmark map", "check benchmark coverage for this dataset",
  "find uncovered O*NET tasks", or "see how rare my data is for AI labs".
---

# benchmark-map

Maps **any kind of data** — accounting, healthcare, software code, legal, customer support, design,
logistics, manufacturing, construction, cars, trucks, cranes, or exports from the October
`measure-*` suite (`measure-data`, `measure-code`, `measure-disk`, `measure-art`,
`measure-studio`, `measure-machine`) — all the way down to the **innermost leaf nodes** of
[Mercor's Benchmark Map of the US Economy](https://www.mercor.com/research/labor-index/benchmark-map/).

**100% offline. Read-only. Zero dependencies. Zero uploads.**
*Independent open-source skill by October. Not affiliated with or endorsed by Mercor.*

`<skill-dir>` below is the folder holding this `SKILL.md`.

## Embedded complete dataset (`data/mercor_benchmark_map.json.gz`)

Every level of the Mercor treemap is embedded locally down to the innermost leaf node:
- **22** US DOL O*NET 30.0 job families (6 of which have **0** covered occupations at >=5 prompts)
- **923** O*NET occupations (SOC code, title, family, exact task counts, coverage shares)
- **18,797** innermost leaf O*NET task statements — each with exact `index_prompts` (across all 29 benchmarks) and `apex_prompts` (Mercor APEX subset), classified as `covered` (`>=5`), `sparse` (`1–4`), or `uncovered` (`0`)
- **29** economic benchmarks (release date, institution, domains, public task count, grading method, URL)
- Mercor's expert review validation metrics (`1,763` expert judgements across `1,013` items: `76.7%` first-choice accepted, `85.4%` listed right), wage-bill & AI-exposure predictors, and APEX occupation scores.

## Workflow

1. **Understand the user's data.** Ask what kind of data they have — or accept:
   - a plain-language description (`--describe`),
   - an existing `measure.json` from `measure-data`, `measure-code`, `measure-disk`, `measure-art`, `measure-studio`, or `measure-machine` (`--measure-json`),
   - a local folder/file to inspect read-only for extensions and column headers only (`--path`),
   - and/or explicit O*NET SOC codes (`--soc`).
2. **Run the offline leaf-level mapper:**
   ```bash
   python3 <skill-dir>/scripts/benchmark_map.py map \
       --label "my-dataset" \
       --describe "GAAP monthly close spreadsheets, AP/AR ledgers, audit workpapers, and tax filings" \
       --out ./benchmark-map-out \
       --emit-llm-packet
   ```
   Or directly from an October `measure-*` run:
   ```bash
   python3 <skill-dir>/scripts/benchmark_map.py map \
       --label "fleet-125-cars" \
       --measure-json ./measure-out/measure.json \
       --out ./benchmark-map-out \
       --emit-llm-packet
   ```
3. **Inspect any occupation down to every innermost leaf task:**
   ```bash
   python3 <skill-dir>/scripts/benchmark_map.py drill --soc 13-2011.00
   python3 <skill-dir>/scripts/benchmark_map.py drill --family "Construction" --only-uncovered
   python3 <skill-dir>/scripts/benchmark_map.py overview --sort gap
   python3 <skill-dir>/scripts/benchmark_map.py benchmarks --family "Legal"
   ```
4. **Agentic second-pass precision check (recommended):**
   Open `./benchmark-map-out/llm_mapping_packet.json` and review the retrieved candidate leaf tasks
   using Mercor's exact O*NET 30.0 rules:
   - Keep **every** leaf task that genuinely matches the user's real workflow (`candidate_paths`).
   - Pick the single strongest leaf task as `primary_mapping`.
   - **Never force a bad mapping** — if a dataset doesn't align with a task, drop it rather than inflating coverage or gap claims.
5. **Present the strategic lab takeaway to the user:**
   - Lead with the **Whitespace Verdict** (`GREENFIELD WHITESPACE`, `HIGH-GAP / UNDERPOWERED`, `MIXED COVERAGE`, or `CROWDED / BENCHMARKED`).
   - Quote the exact counts of **0-prompt uncovered tasks**, **1–4 prompt sparse tasks**, and **>=5 prompt covered tasks** from `benchmark_map_report.md`.
   - Name the exact **competing benchmarks** from Mercor's 29-index (if any) and explain how to position or enrich the dataset for AI labs.

## Hard rules

- **Read-only. Never modify, upload, or copy user data.**
- **Never emit raw PII, VINs, file paths, or dataset contents** into `benchmark_map_report.md` or `benchmark_map_result.json`.
- **Always cite exact counts from the snapshot** (`208/923` occupations, `924/18,797` tasks at `>=5` prompts; `29` benchmarks) and clearly state Mercor's 5-prompt threshold and provisional nature (29 initial benchmarks).
- **Attribution:** Always credit Mercor's US Benchmark Map and US DOL O*NET 30.0, and never imply affiliation with Mercor.
