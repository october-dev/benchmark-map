# Agents

Read [SKILL.md](SKILL.md) first.

Hard rules:
- Run offline using the embedded `data/mercor_benchmark_map.json.gz` (all 22 families, 923 occupations, 18,797 leaf tasks, 29 benchmarks).
- Read-only: never modify, move, or upload user files.
- Never leak PII, raw VINs, emails, or local file paths into reports.
- When doing second-pass leaf task refinement over `llm_mapping_packet.json`, follow Mercor / Wang et al. discipline: never force a mapping if no leaf task genuinely aligns.
- Always credit Mercor's US Benchmark Map and US DOL O*NET 30.0 and state that `october-dev/benchmark-map` is independent and not affiliated with Mercor.
