#!/usr/bin/env python3
"""Build the normalized offline Mercor Benchmark Map snapshot (22 families, 923 occupations, 18,797 leaf tasks, 29 benchmarks).

Reads cached public HTML/JSON inputs (from https://www.mercor.com/research/labor-index/benchmark-map/
and its public Sanity task detail JSON) and writes:
  - data/mercor_benchmark_map.json.gz  (complete 3-level nested taxonomy down to every leaf task)
  - data/metadata.json                 (lightweight summary metadata & 22-family / 29-benchmark index)
"""
from __future__ import annotations

import argparse
import gzip
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def extract_next_data(html_path: Path) -> dict[str, Any]:
    raw = html_path.read_text(encoding="utf-8")
    m = re.search(r'<script[^>]*id="__NEXT_DATA__"[^>]*>(.*?)</script>', raw, re.S)
    if not m:
        raise RuntimeError(f"Could not find __NEXT_DATA__ in {html_path}")
    return json.loads(m.group(1))["props"]["pageProps"]


def coverage_status(index_prompts: int) -> str:
    if index_prompts >= 5:
        return "covered"
    if index_prompts >= 1:
        return "sparse"
    return "uncovered"


def build(map_html: Path, bench_html: Path, meth_html: Path, tasks_json: Path, out_dir: Path) -> None:
    pp_map = extract_next_data(map_html)
    pp_bench = extract_next_data(bench_html)
    pp_meth = extract_next_data(meth_html)
    raw_tasks: dict[str, list[list[Any]]] = json.loads(tasks_json.read_text(encoding="utf-8"))

    # Map family short names used on the Benchmarks tab -> canonical O*NET 30.0 family names
    BENCH_FAM_ALIAS = {
        "Business & Financial": "Business and Financial Operations",
        "Office & Admin Support": "Office and Administrative Support",
        "Sales": "Sales and Related",
        "Installation, Maintenance & Repair": "Installation, Maintenance, and Repair",
        "Architecture & Engineering": "Architecture and Engineering",
        "Construction & Extraction": "Construction and Extraction",
        "Management": "Management",
        "Legal": "Legal",
        "Healthcare Practitioners": "Healthcare Practitioners and Technical",
        "Arts, Design & Media": "Arts, Design, Entertainment, Sports, and Media",
        "Community & Social Service": "Community and Social Service",
        "Life, Physical & Social Science": "Life, Physical, and Social Science",
        "Computer & Mathematical": "Computer and Mathematical",
        "Education & Library": "Educational Instruction and Library",
        "Broad / cross-occupational": "Broad / cross-occupational",
    }

    benchmarks = []
    family_to_benchmarks: dict[str, list[str]] = {}
    broad_benchmarks: list[str] = []
    for b in pp_bench["benchmarks"]:
        canonical_fams = [BENCH_FAM_ALIAS.get(f, f) for f in b.get("families", [])]
        entry = {
            "name": b["name"],
            "released": b.get("released"),
            "institution": b.get("institution"),
            "institution_full": b.get("institutionFull"),
            "families": canonical_fams,
            "public_tasks": b.get("publicTasks"),
            "grading": b.get("grading"),
            "link": b.get("link"),
        }
        benchmarks.append(entry)
        for cf in canonical_fams:
            if cf == "Broad / cross-occupational":
                broad_benchmarks.append(b["name"])
            else:
                family_to_benchmarks.setdefault(cf, []).append(b["name"])

    families_out = []
    occupations_out: dict[str, dict[str, Any]] = {}

    total_occs = 0
    total_tasks = 0
    occ_idx5 = 0
    occ_idx1 = 0
    occ_apex5 = 0
    occ_apex1 = 0
    task_idx5 = 0
    task_idx1 = 0
    task_apex5 = 0
    task_apex1 = 0

    for fam in pp_map["families"]:
        fname = fam["name"]
        fam_occs_codes = []
        f_tasks = f_idx5 = f_idx1 = f_apex5 = f_apex1 = 0
        f_occ_idx5 = f_occ_idx1 = f_occ_apex5 = 0

        for occ in fam["occs"]:
            code, title, n_tasks, a1, i1, a5, i5 = occ
            leaf_raw = raw_tasks[code]
            assert len(leaf_raw) == n_tasks, f"Task count mismatch for {code}"
            assert sum(1 for _, a, _ in leaf_raw if a >= 1) == a1
            assert sum(1 for _, _, i in leaf_raw if i >= 1) == i1
            assert sum(1 for _, a, _ in leaf_raw if a >= 5) == a5
            assert sum(1 for _, _, i in leaf_raw if i >= 5) == i5

            leaves = [
                {
                    "idx": idx + 1,
                    "task": stmt,
                    "apex_prompts": int(ap),
                    "index_prompts": int(ip),
                    "status": coverage_status(int(ip)),
                }
                for idx, (stmt, ap, ip) in enumerate(leaf_raw)
            ]

            occ_status = "covered" if i5 > 0 else ("sparse" if i1 > 0 else "uncovered")
            occupations_out[code] = {
                "soc_code": code,
                "title": title,
                "family": fname,
                "total_tasks": n_tasks,
                "apex_tasks_ge_1": a1,
                "index_tasks_ge_1": i1,
                "apex_tasks_ge_5": a5,
                "index_tasks_ge_5": i5,
                "uncovered_tasks_at_5": n_tasks - i5,
                "zero_prompt_tasks": n_tasks - i1,
                "coverage_share_at_5": round(i5 / n_tasks, 4) if n_tasks else 0.0,
                "coverage_share_at_1": round(i1 / n_tasks, 4) if n_tasks else 0.0,
                "status": occ_status,
                "total_index_prompt_matches": sum(int(ip) for _, _, ip in leaf_raw),
                "total_apex_prompt_matches": sum(int(ap) for _, ap, _ in leaf_raw),
                "tasks": leaves,
            }
            fam_occs_codes.append(code)
            total_occs += 1
            total_tasks += n_tasks
            f_tasks += n_tasks
            f_idx5 += i5
            f_idx1 += i1
            f_apex5 += a5
            f_apex1 += a1
            if i5 > 0:
                occ_idx5 += 1
                f_occ_idx5 += 1
            if i1 > 0:
                occ_idx1 += 1
                f_occ_idx1 += 1
            if a5 > 0:
                occ_apex5 += 1
                f_occ_apex5 += 1
            if a1 > 0:
                occ_apex1 += 1

        task_idx5 += f_idx5
        task_idx1 += f_idx1
        task_apex5 += f_apex5
        task_apex1 += f_apex1

        families_out.append({
            "name": fname,
            "occupation_count": len(fam_occs_codes),
            "occupations_covered_at_5": f_occ_idx5,
            "occupations_covered_at_1": f_occ_idx1,
            "occupations_apex_at_5": f_occ_apex5,
            "occupation_coverage_share_at_5": round(f_occ_idx5 / len(fam_occs_codes), 4) if fam_occs_codes else 0.0,
            "total_tasks": f_tasks,
            "tasks_covered_at_5": f_idx5,
            "tasks_covered_at_1": f_idx1,
            "tasks_apex_at_5": f_apex5,
            "task_coverage_share_at_5": round(f_idx5 / f_tasks, 4) if f_tasks else 0.0,
            "domain_benchmarks": sorted(family_to_benchmarks.get(fname, [])),
            "occupation_codes": fam_occs_codes,
        })

    # Verify exact Mercor headline totals
    assert total_occs == 923, f"Expected 923 occupations, got {total_occs}"
    assert total_tasks == 18797, f"Expected 18797 tasks, got {total_tasks}"
    assert occ_idx5 == 208, f"Expected 208 covered occupations (>=5), got {occ_idx5}"
    assert task_idx5 == 924, f"Expected 924 covered tasks (>=5), got {task_idx5}"
    assert len(benchmarks) == 29, f"Expected 29 benchmarks, got {len(benchmarks)}"

    meta = {
        "source": "Mercor US Benchmark Map (https://www.mercor.com/research/labor-index/benchmark-map/)",
        "taxonomy": "US Department of Labor O*NET 30.0",
        "attribution_notice": (
            "Independent open-source mapping skill by October (https://github.com/october-dev/benchmark-map). "
            "Not affiliated with or endorsed by Mercor."
        ),
        "snapshot_utc": datetime.now(tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "counts": {
            "benchmarks": len(benchmarks),
            "families": len(families_out),
            "zero_coverage_families_at_5": sum(1 for f in families_out if f["occupations_covered_at_5"] == 0),
            "occupations_total": total_occs,
            "occupations_covered_index_ge_5": occ_idx5,
            "occupations_covered_index_ge_1": occ_idx1,
            "occupations_covered_apex_ge_5": occ_apex5,
            "occupations_covered_apex_ge_1": occ_apex1,
            "tasks_total": total_tasks,
            "tasks_covered_index_ge_5": task_idx5,
            "tasks_covered_index_ge_1": task_idx1,
            "tasks_covered_apex_ge_5": task_apex5,
            "tasks_covered_apex_ge_1": task_apex1,
            "working_hours_low_or_no_coverage_headline": "90%",
        },
        "broad_benchmarks": sorted(broad_benchmarks),
        "expert_review_validation": pp_meth.get("review"),
    }

    full_snapshot = {
        "meta": meta,
        "benchmarks": benchmarks,
        "families": families_out,
        "occupations": occupations_out,
        "predictors": pp_map.get("predictors"),
        "apex_scores": pp_map.get("apexScores"),
    }

    out_dir.mkdir(parents=True, exist_ok=True)
    gz_path = out_dir / "mercor_benchmark_map.json.gz"
    with gzip.open(gz_path, "wt", encoding="utf-8", compresslevel=9) as f:
        json.dump(full_snapshot, f, separators=(",", ":"), ensure_ascii=False)

    meta_out = {
        "meta": meta,
        "benchmarks": benchmarks,
        "families": [{k: v for k, v in fam.items() if k != "occupation_codes"} for fam in families_out],
    }
    (out_dir / "metadata.json").write_text(json.dumps(meta_out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(
        f"Built snapshot OK: {total_occs} occupations, {total_tasks} leaf tasks, {len(benchmarks)} benchmarks | "
        f"gz={gz_path.stat().st_size:,} bytes"
    )


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--map-html", default="/tmp/mercor_map.html")
    ap.add_argument("--bench-html", default="/tmp/mercor_benchmarks.html")
    ap.add_argument("--meth-html", default="/tmp/mercor_methodology.html")
    ap.add_argument("--tasks-json", default="/tmp/mercor_sanity.json")
    ap.add_argument("--out", default=str(Path(__file__).resolve().parent.parent / "data"))
    args = ap.parse_args()
    build(Path(args.map_html), Path(args.bench_html), Path(args.meth_html), Path(args.tasks_json), Path(args.out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
