#!/usr/bin/env python3
"""benchmark-map: map any dataset, workflow, or October measure-* export onto
Mercor's Benchmark Map of the US Economy (22 O*NET 30.0 families, 923 occupations,
18,797 innermost leaf tasks, and all 29 benchmarks).

100% offline. Read-only. Zero external dependencies. Privacy-preserving.
Independent open-source tool by October — not affiliated with Mercor.
"""
from __future__ import annotations

import argparse
import csv
import gzip
import json
import math
import os
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

VERSION = "0.1.0"
SKILL_DIR = Path(__file__).resolve().parent.parent
DATA_GZ = SKILL_DIR / "data" / "mercor_benchmark_map.json.gz"

STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from", "has", "have",
    "in", "into", "is", "it", "its", "of", "on", "or", "other", "such", "that",
    "the", "their", "them", "they", "this", "to", "using", "with", "within", "all",
    "any", "can", "data", "dataset", "datasets", "files", "file", "logs", "log",
    "our", "we", "you", "your", "etc", "via", "also", "more", "most", "some",
}

# Domain expansion dictionary: maps real-world industry/tool/data jargon -> O*NET vocabulary
DOMAIN_SYNONYMS: dict[str, list[str]] = {
    "accounting": ["accountant", "auditor", "bookkeeping", "ledger", "financial", "tax", "payroll", "invoice", "reconcile"],
    "quickbooks": ["accounting", "bookkeeping", "ledger", "invoice", "payroll", "accounts", "payable", "receivable"],
    "xero": ["accounting", "bookkeeping", "ledger", "invoice", "financial", "reconcile"],
    "gaap": ["accounting", "auditing", "financial", "statements", "compliance", "accountant"],
    "erp": ["accounting", "inventory", "procurement", "supply", "chain", "financial", "ledger"],
    "audit": ["auditing", "auditor", "compliance", "financial", "controls", "inspect"],
    "tax": ["tax", "returns", "accountant", "preparer", "irs", "compliance", "deductions"],
    "healthcare": ["medical", "patient", "clinical", "hospital", "nursing", "physician", "diagnosis", "health"],
    "ehr": ["medical", "records", "patient", "clinical", "charting", "health", "information", "billing", "coding"],
    "epic": ["medical", "records", "patient", "clinical", "nursing", "hospital", "health"],
    "dicom": ["radiology", "imaging", "diagnostic", "radiologic", "medical", "patient", "scans"],
    "icd": ["medical", "coding", "billing", "records", "diagnosis", "insurance", "claims"],
    "nursing": ["nurse", "patient", "medication", "vital", "care", "clinical", "hospital"],
    "icu": ["critical", "care", "nurse", "patient", "vital", "monitoring", "medication"],
    "pharma": ["pharmaceutical", "pharmacist", "drug", "clinical", "trials", "chemistry", "regulatory"],
    "biotech": ["biological", "laboratory", "clinical", "research", "genomics", "biochemistry"],
    "code": ["software", "programming", "developer", "code", "testing", "debugging", "application", "computer"],
    "github": ["software", "developer", "programming", "code", "version", "testing", "systems"],
    "repo": ["software", "developer", "programming", "code", "engineering", "testing"],
    "python": ["software", "programming", "developer", "computer", "scripts", "data", "analysis"],
    "typescript": ["software", "web", "developer", "programming", "application", "interface"],
    "kubernetes": ["systems", "network", "computer", "infrastructure", "server", "administrator", "cloud"],
    "devops": ["systems", "network", "infrastructure", "deployment", "monitoring", "administrator"],
    "cybersecurity": ["security", "information", "network", "vulnerability", "incident", "threat", "analyst"],
    "sql": ["database", "data", "administrator", "analytics", "query", "warehouse"],
    "car": ["automotive", "vehicle", "mechanic", "diagnostic", "engine", "repair", "inspection", "brake"],
    "obd": ["automotive", "diagnostic", "vehicle", "engine", "emissions", "fault", "mechanic", "technician", "electronic"],
    "obd2": ["automotive", "diagnostic", "vehicle", "engine", "emissions", "fault", "mechanic", "technician"],
    "canbus": ["automotive", "vehicle", "diagnostic", "electronic", "sensor", "telemetry", "engine", "control"],
    "j1939": ["heavy", "equipment", "diesel", "truck", "crane", "excavator", "hydraulic", "mechanic", "engine"],
    "crane": ["crane", "tower", "hoist", "rigging", "load", "boom", "lifting", "construction", "operator"],
    "excavator": ["excavating", "excavator", "earthmoving", "heavy", "equipment", "construction", "hydraulic", "operator"],
    "truck": ["truck", "tractor", "trailer", "freight", "cargo", "delivery", "driver", "transportation", "diesel"],
    "fleet": ["fleet", "dispatch", "transportation", "logistics", "vehicle", "maintenance", "truck", "driver"],
    "construction": ["construction", "building", "site", "carpenter", "electrician", "plumber", "heavy", "equipment", "contractor", "blueprint"],
    "bim": ["architectural", "cad", "blueprint", "construction", "structural", "civil", "engineering", "drafting"],
    "cad": ["drafting", "architectural", "mechanical", "engineering", "drawings", "specifications", "design"],
    "ecu": ["automotive", "engine", "calibration", "ignition", "fuel", "diagnostic", "tuning", "mechanic"],
    "legal": ["lawyer", "attorney", "paralegal", "contract", "litigation", "statutes", "compliance", "briefs", "discovery"],
    "contract": ["legal", "contracts", "agreements", "lawyer", "procurement", "negotiate", "compliance"],
    "crm": ["sales", "customer", "account", "pipeline", "prospect", "client", "support", "marketing"],
    "salesforce": ["sales", "customer", "account", "crm", "revenue", "client", "representative"],
    "zendesk": ["customer", "service", "support", "tickets", "complaints", "troubleshoot", "help"],
    "jira": ["software", "project", "issues", "bugs", "tracking", "engineering", "product"],
    "slack": ["communication", "coordination", "project", "team", "operations", "support"],
    "figma": ["graphic", "design", "interface", "visual", "layout", "multimedia", "artist"],
    "unity": ["game", "video", "multimedia", "3d", "software", "graphics", "animation", "developer"],
    "unreal": ["game", "3d", "graphics", "animation", "multimedia", "software", "developer"],
    "logistics": ["logistics", "supply", "chain", "warehouse", "shipping", "freight", "inventory", "distribution"],
    "warehouse": ["warehouse", "inventory", "forklift", "shipping", "receiving", "material", "moving", "stock"],
    "manufacturing": ["production", "manufacturing", "assembly", "cnc", "machinist", "quality", "control", "factory"],
    "cnc": ["machinist", "computer", "numerically", "controlled", "tool", "programming", "production", "metal"],
    "insurance": ["insurance", "claims", "underwriting", "adjuster", "actuary", "policy", "risk"],
    "banking": ["bank", "loan", "credit", "teller", "financial", "investment", "mortgage", "compliance"],
    "hr": ["human", "resources", "recruiting", "payroll", "benefits", "training", "compensation", "employee"],
    "education": ["teacher", "instruction", "curriculum", "student", "classroom", "grading", "tutor", "professor"],
    "agriculture": ["farm", "agricultural", "crop", "livestock", "tractor", "irrigation", "harvest", "forestry"],
    "hospitality": ["hotel", "restaurant", "food", "kitchen", "guest", "reservation", "concierge", "housekeeping"],
    "retail": ["retail", "cashier", "merchandise", "inventory", "store", "customer", "sales"],
}

EXT_DOMAIN_HINTS: dict[str, list[str]] = {
    ".py": ["software", "programming", "developer"],
    ".ts": ["software", "web", "developer"],
    ".tsx": ["software", "web", "developer"],
    ".js": ["software", "web", "developer"],
    ".rs": ["software", "systems", "developer"],
    ".go": ["software", "systems", "developer"],
    ".cpp": ["software", "engineering", "developer"],
    ".sql": ["database", "analytics", "data"],
    ".xlsx": ["spreadsheet", "financial", "accounting", "analyst"],
    ".xls": ["spreadsheet", "financial", "accounting"],
    ".dbc": ["automotive", "canbus", "vehicle", "diagnostic"],
    ".asc": ["automotive", "canbus", "vehicle", "diagnostic"],
    ".blf": ["automotive", "canbus", "vehicle", "diagnostic"],
    ".mf4": ["automotive", "canbus", "vehicle", "telemetry"],
    ".candump": ["automotive", "canbus", "j1939", "vehicle"],
    ".msl": ["automotive", "ecu", "engine", "diagnostic"],
    ".dcm": ["radiology", "dicom", "medical", "imaging"],
    ".hl7": ["healthcare", "ehr", "medical", "clinical"],
    ".dwg": ["cad", "architectural", "construction", "drafting"],
    ".dxf": ["cad", "architectural", "engineering", "drafting"],
    ".ifc": ["bim", "construction", "architectural", "engineering"],
    ".psd": ["graphic", "design", "visual", "artist"],
    ".fig": ["graphic", "design", "interface", "visual"],
    ".blend": ["3d", "animation", "multimedia", "artist"],
    ".fbx": ["3d", "game", "animation", "multimedia"],
    ".docx": ["documents", "office", "administrative", "writing"],
    ".pdf": ["documents", "reports", "compliance"],
}

TOKEN_RE = re.compile(r"[a-z0-9]+")


def stem(tok: str) -> str:
    if len(tok) <= 3:
        return tok
    for suf in ("ations", "ation", "ments", "ment", "ings", "ing", "ities", "ity", "ers", "ors", "ies", "ed", "es", "s"):
        if tok.endswith(suf) and len(tok) - len(suf) >= 3:
            if suf == "ies":
                return tok[:-3] + "y"
            return tok[: -len(suf)]
    return tok


def tokenize(text: str, expand_synonyms: bool = False) -> list[str]:
    raw = TOKEN_RE.findall(text.lower())
    out: list[str] = []
    for t in raw:
        if len(t) <= 1 or t in STOPWORDS:
            continue
        out.append(stem(t))
        if expand_synonyms and t in DOMAIN_SYNONYMS:
            for syn in DOMAIN_SYNONYMS[t]:
                out.append(stem(syn))
    return out


def load_snapshot() -> dict[str, Any]:
    if not DATA_GZ.exists():
        raise SystemExit(f"Snapshot missing at {DATA_GZ}. Run scripts/build_snapshot.py first.")
    with gzip.open(DATA_GZ, "rt", encoding="utf-8") as f:
        return json.load(f)


def fmt_pct(num: float, den: float) -> str:
    if not den:
        return "0.0%"
    return f"{(100.0 * num / den):.1f}%"


def extract_signals_from_measure_json(path: Path) -> tuple[str, list[str]]:
    """Extract safe domain descriptors from any October measure-* output (measure-data/code/disk/machine/art/studio)."""
    d = json.loads(path.read_text(encoding="utf-8"))
    tool = str(d.get("tool", "measure")).lower()
    bits: list[str] = []
    notes: list[str] = []

    if tool == "measure-machine" or "aggregate" in d and "protocols" in d.get("aggregate", {}):
        agg = d.get("aggregate", {})
        for s in d.get("sources", []):
            mc = s.get("machine_class", "")
            if mc:
                bits.append(mc.replace("_", " "))
        for p in agg.get("protocols", []):
            bits.append(p)
        for c in agg.get("telemetry", {}).get("control_signals_detected", [])[:20]:
            bits.append(c.replace("_", " "))
        for cat in d.get("category_status", []):
            if cat.get("status") in {"inspected", "self_reported"}:
                bits.append(cat.get("label_text", ""))
        notes.append(f"Loaded measure-machine export ({agg.get('real_vs_simulated', {}).get('distinct_real_assets', 0)} real assets, protocols: {', '.join(agg.get('protocols', [])) or 'n/a'}).")
    else:
        # Generic measure-data / measure-code / measure-disk / measure-studio / measure-art support
        for s in d.get("sources", []):
            if isinstance(s, dict):
                for k in ("source", "kind", "tool", "language", "primary_language"):
                    if isinstance(s.get(k), str):
                        bits.append(s[k])
        for cat in d.get("category_status", []) or d.get("categories", []):
            if isinstance(cat, dict) and cat.get("status") in {"inspected", "self_reported"}:
                bits.append(str(cat.get("category") or cat.get("name") or ""))
        for td in d.get("tools_detected", []) or d.get("tools_owner_reported", []):
            if isinstance(td, dict) and td.get("tool"):
                bits.append(str(td["tool"]))
            elif isinstance(td, str):
                bits.append(td)
        if isinstance(d.get("languages"), dict):
            bits.extend(list(d["languages"].keys())[:10])
        notes.append(f"Loaded October measure JSON ({len(bits)} safe domain signals extracted).")

    return " ".join(bits), notes


def extract_signals_from_path(root: Path, max_files: int = 300) -> tuple[str, list[str]]:
    """Read-only structural census of a local path: file extensions & CSV/JSON header names only (zero PII)."""
    ext_counts: Counter[str] = Counter()
    header_terms: Counter[str] = Counter()
    files_seen = 0
    targets: list[Path] = []
    if root.is_file():
        targets = [root]
    else:
        for dp, dns, fns in os.walk(root):
            dns[:] = sorted(d for d in dns if not d.startswith(".") and d not in {"node_modules", ".git", "__pycache__", ".venv"})
            for fn in sorted(fns):
                if not fn.startswith("."):
                    targets.append(Path(dp) / fn)
                    if len(targets) >= max_files:
                        break
            if len(targets) >= max_files:
                break

    for p in targets:
        if not p.is_file():
            continue
        files_seen += 1
        ext = p.suffix.lower()
        if ext:
            ext_counts[ext] += 1
        if ext in {".csv", ".tsv"}:
            try:
                with p.open("r", encoding="utf-8", errors="replace", newline="") as f:
                    r = csv.reader(f, delimiter="\t" if ext == ".tsv" else ",")
                    hdr = next(r, [])
                    for col in hdr[:40]:
                        col = col.strip()
                        if 2 <= len(col) <= 40:
                            header_terms[col.replace("_", " ")] += 1
            except OSError:
                pass
        elif ext in {".json", ".jsonl"}:
            try:
                with p.open("r", encoding="utf-8", errors="replace") as f:
                    first = f.read(4096)
                obj = json.loads(first.splitlines()[0]) if ext == ".jsonl" else json.loads(first)
                if isinstance(obj, dict):
                    for k in list(obj.keys())[:30]:
                        if 2 <= len(k) <= 40:
                            header_terms[k.replace("_", " ")] += 1
            except Exception:
                pass

    bits: list[str] = []
    for ext, cnt in ext_counts.most_common(12):
        if ext in EXT_DOMAIN_HINTS:
            bits.extend(EXT_DOMAIN_HINTS[ext] * min(3, max(1, cnt // 5 + 1)))
    for h, _ in header_terms.most_common(40):
        bits.append(h)

    summary = f"Scanned {files_seen} local files (read-only structure only; top extensions: {', '.join(f'{e}({c})' for e, c in ext_counts.most_common(6)) or 'none'})."
    return " ".join(bits), [summary]


class BM25Index:
    """Fast pure-Python BM25 over all 923 occupations and all 18,797 innermost leaf tasks."""

    def __init__(self, snap: dict[str, Any]) -> None:
        self.snap = snap
        self.occ_docs: list[tuple[str, list[str]]] = []
        self.task_docs: list[tuple[str, int, list[str]]] = []
        self.occ_df: Counter[str] = Counter()
        self.task_df: Counter[str] = Counter()

        for code, occ in snap["occupations"].items():
            # Occupation doc = title (3x weight) + family (1x) + sample task vocabulary
            title_toks = tokenize(occ["title"])
            fam_toks = tokenize(occ["family"])
            all_t_toks: list[str] = []
            for t in occ["tasks"]:
                tt = tokenize(t["task"])
                # Include occupation title tokens once in each leaf task doc for semantic context
                leaf_doc = tt + title_toks
                self.task_docs.append((code, t["idx"], leaf_doc))
                for w in set(leaf_doc):
                    self.task_df[w] += 1
                all_t_toks.extend(tt)
            occ_doc = title_toks * 4 + fam_toks * 2 + all_t_toks
            self.occ_docs.append((code, occ_doc))
            for w in set(occ_doc):
                self.occ_df[w] += 1

        self.occ_avgdl = sum(len(d) for _, d in self.occ_docs) / max(1, len(self.occ_docs))
        self.task_avgdl = sum(len(d) for _, _, d in self.task_docs) / max(1, len(self.task_docs))

    def score_query(self, query_text: str, explicit_socs: list[str] | None = None, top_occs: int = 12, top_tasks: int = 40) -> dict[str, Any]:
        q_toks = tokenize(query_text, expand_synonyms=True)
        q_counts = Counter(q_toks)
        k1, b = 1.5, 0.75

        n_occ = len(self.occ_docs)
        occ_scores: dict[str, float] = {}
        for code, doc in self.occ_docs:
            if not q_counts:
                continue
            tf = Counter(doc)
            dl = len(doc)
            sc = 0.0
            for term, qf in q_counts.items():
                f = tf.get(term, 0)
                if not f:
                    continue
                df = self.occ_df.get(term, 0)
                idf = math.log(1.0 + (n_occ - df + 0.5) / (df + 0.5))
                sc += math.log1p(qf) * idf * (f * (k1 + 1.0)) / (f + k1 * (1.0 - b + b * dl / self.occ_avgdl))
            if sc > 0:
                occ_scores[code] = sc

        # Boost explicitly supplied SOC codes
        for soc in explicit_socs or []:
            if soc in self.snap["occupations"]:
                occ_scores[soc] = max(occ_scores.get(soc, 0.0), 50.0) + 25.0

        ranked_occs = sorted(occ_scores.items(), key=lambda x: -x[1])[:top_occs]
        top_occ_map = dict(ranked_occs)

        # Score all 18,797 leaf tasks (giving gentle prior boost to tasks inside top occupations)
        n_task = len(self.task_docs)
        task_hits: list[tuple[float, str, int]] = []
        max_occ_sc = ranked_occs[0][1] if ranked_occs else 1.0

        for code, idx, doc in self.task_docs:
            tf = Counter(doc)
            dl = len(doc)
            sc = 0.0
            for term, qf in q_counts.items():
                f = tf.get(term, 0)
                if not f:
                    continue
                df = self.task_df.get(term, 0)
                idf = math.log(1.0 + (n_task - df + 0.5) / (df + 0.5))
                sc += math.log1p(qf) * idf * (f * (k1 + 1.0)) / (f + k1 * (1.0 - b + b * dl / self.task_avgdl))
            if explicit_socs and code in explicit_socs:
                sc += 10.0
            if sc > 0:
                occ_prior = 1.0 + 0.35 * (top_occ_map.get(code, 0.0) / max_occ_sc)
                task_hits.append((sc * occ_prior, code, idx))

        task_hits.sort(key=lambda x: -x[0])
        top_task_rows = task_hits[:top_tasks]
        return {
            "query_terms": [t for t, _ in q_counts.most_common(25)],
            "ranked_occupations": ranked_occs,
            "ranked_tasks": top_task_rows,
        }


def verdict_for_gap(uncovered_share_at_5: float, zero_prompt_share: float) -> tuple[str, str]:
    if uncovered_share_at_5 >= 0.85 and zero_prompt_share >= 0.50:
        return (
            "GREENFIELD WHITESPACE",
            "Over 85% of your mapped O*NET leaf tasks have NO benchmark coverage (>=5 prompts) on Mercor's map, "
            "and over half have zero prompts at all. High scarcity value for AI labs building novel RL environments, "
            "evals, and multimodal datasets.",
        )
    if uncovered_share_at_5 >= 0.60:
        return (
            "HIGH-GAP / UNDERPOWERED",
            "Most of your mapped leaf tasks are uncovered or sparse (<5 prompts). Strong opportunity to publish a "
            "targeted benchmark or license grounded real-world trajectories to close a major economic blind spot.",
        )
    if uncovered_share_at_5 >= 0.30:
        return (
            "MIXED COVERAGE",
            "Roughly half your mapped tasks overlap existing public benchmarks while key workflows remain uncovered. "
            "Focus dataset packaging and evals specifically on the uncovered leaf tasks below.",
        )
    return (
        "CROWDED / BENCHMARKED",
        "Existing public benchmarks already cover most of these O*NET tasks. Differentiate on real enterprise "
        "messiness, multimodal sensor/video pairing, cryptographic provenance, or harder long-horizon edge cases.",
    )


def cmd_overview(args: argparse.Namespace) -> None:
    snap = load_snapshot()
    c = snap["meta"]["counts"]
    print(f"# Mercor US Benchmark Map Snapshot ({snap['meta']['taxonomy']})")
    print(
        f"Benchmarks: {c['benchmarks']} | Families: {c['families']} ({c['zero_coverage_families_at_5']} with 0 covered occupations) | "
        f"Occupations covered (>=5): {c['occupations_covered_index_ge_5']}/{c['occupations_total']} ({fmt_pct(c['occupations_covered_index_ge_5'], c['occupations_total'])}) | "
        f"Tasks covered (>=5): {c['tasks_covered_index_ge_5']}/{c['tasks_total']} ({fmt_pct(c['tasks_covered_index_ge_5'], c['tasks_total'])})"
    )
    print(
        f"APEX-only covered (>=5): {c['occupations_covered_apex_ge_5']}/{c['occupations_total']} occupations, "
        f"{c['tasks_covered_apex_ge_5']}/{c['tasks_total']} tasks\n"
    )
    fams = list(snap["families"])
    if args.only_uncovered:
        fams = [f for f in fams if f["occupations_covered_at_5"] == 0]
    if args.sort == "coverage":
        fams.sort(key=lambda f: -f["occupation_coverage_share_at_5"])
    elif args.sort == "gap":
        fams.sort(key=lambda f: (f["occupation_coverage_share_at_5"], -f["total_tasks"]))
    else:
        fams.sort(key=lambda f: -f["occupation_count"])

    print(f"{'Job Family':48s} | {'Occs (>=5)':12s} | {'Tasks (>=5)':14s} | {'Tasks (>=1)':14s} | {'Domain Benchmarks'}")
    print("-" * 124)
    for f in fams:
        oc = f"{f['occupations_covered_at_5']:2d}/{f['occupation_count']:<3d} ({fmt_pct(f['occupations_covered_at_5'], f['occupation_count']):>5s})"
        tc5 = f"{f['tasks_covered_at_5']:3d}/{f['total_tasks']:<4d} ({fmt_pct(f['tasks_covered_at_5'], f['total_tasks']):>4s})"
        tc1 = f"{f['tasks_covered_at_1']:3d}/{f['total_tasks']:<4d} ({fmt_pct(f['tasks_covered_at_1'], f['total_tasks']):>4s})"
        bms = ", ".join(f["domain_benchmarks"][:3]) + (f" +{len(f['domain_benchmarks'])-3}" if len(f["domain_benchmarks"]) > 3 else "") if f["domain_benchmarks"] else "NONE"
        print(f"{f['name']:48s} | {oc:12s} | {tc5:14s} | {tc1:14s} | {bms}")


def cmd_benchmarks(args: argparse.Namespace) -> None:
    snap = load_snapshot()
    bms = snap["benchmarks"]
    if args.family:
        q = args.family.lower()
        bms = [b for b in bms if any(q in f.lower() for f in b["families"])]
    if args.grading:
        g = args.grading.lower()
        bms = [b for b in bms if g in str(b.get("grading", "")).lower()]
    if args.json:
        print(json.dumps(bms, indent=2))
        return
    print(f"Showing {len(bms)} of {len(snap['benchmarks'])} benchmarks:\n")
    print(f"{'Benchmark':26s} | {'Rel':7s} | {'Tasks':6s} | {'Grading':18s} | {'Families'}")
    print("-" * 116)
    for b in bms:
        print(f"{b['name']:26s} | {str(b['released']):7s} | {str(b['public_tasks']):6s} | {str(b['grading']):18s} | {', '.join(b['families'])}")


def cmd_drill(args: argparse.Namespace) -> None:
    snap = load_snapshot()
    if args.soc or args.occupation:
        matches = []
        if args.soc:
            if args.soc in snap["occupations"]:
                matches = [snap["occupations"][args.soc]]
            else:
                matches = [o for c, o in snap["occupations"].items() if args.soc in c]
        else:
            q = args.occupation.lower()
            matches = [o for o in snap["occupations"].values() if q in o["title"].lower()]
        if not matches:
            raise SystemExit("No matching occupation found.")
        for occ in matches[: args.limit]:
            fam_obj = next(f for f in snap["families"] if f["name"] == occ["family"])
            print(f"\n=== {occ['soc_code']} — {occ['title']} ===")
            print(f"Family: {occ['family']} | Status: {occ['status'].upper()}")
            print(
                f"Tasks: {occ['total_tasks']} total | "
                f"Covered (>=5 idx): {occ['index_tasks_ge_5']} ({fmt_pct(occ['index_tasks_ge_5'], occ['total_tasks'])}) | "
                f"Sparse (1-4 idx): {occ['index_tasks_ge_1'] - occ['index_tasks_ge_5']} | "
                f"Uncovered (0 idx): {occ['zero_prompt_tasks']} | "
                f"APEX (>=5): {occ['apex_tasks_ge_5']}"
            )
            print(f"Family benchmarks: {', '.join(fam_obj['domain_benchmarks']) or 'NONE (broad benchmarks only)'}\n")
            for t in occ["tasks"]:
                if args.only_uncovered and t["status"] == "covered":
                    continue
                badge = {"covered": "COVERED  ", "sparse": "SPARSE   ", "uncovered": "UNCOVERED"}[t["status"]]
                print(f"  [{badge}] #{t['idx']:02d} (idx={t['index_prompts']:3d}, apex={t['apex_prompts']:2d}) {t['task']}")
        return

    if args.family:
        q = args.family.lower()
        fams = [f for f in snap["families"] if q in f["name"].lower()]
        if not fams:
            raise SystemExit(f"No job family matching {args.family!r}.")
        for fam in fams:
            print(f"\n=== {fam['name']} ({fam['occupation_count']} occupations, {fam['total_tasks']} tasks) ===")
            print(
                f"Covered occupations (>=5): {fam['occupations_covered_at_5']}/{fam['occupation_count']} "
                f"({fmt_pct(fam['occupations_covered_at_5'], fam['occupation_count'])}) | "
                f"Covered tasks (>=5): {fam['tasks_covered_at_5']}/{fam['total_tasks']} "
                f"({fmt_pct(fam['tasks_covered_at_5'], fam['total_tasks'])})"
            )
            print(f"Domain benchmarks: {', '.join(fam['domain_benchmarks']) or 'NONE'}\n")
            occs = [snap["occupations"][c] for c in fam["occupation_codes"]]
            occs.sort(key=lambda o: (-o["index_tasks_ge_5"], -o["index_tasks_ge_1"], o["soc_code"]))
            for o in occs:
                if args.only_uncovered and o["index_tasks_ge_5"] > 0:
                    continue
                print(
                    f"  {o['soc_code']} | {o['status']:9s} | idx>=5: {o['index_tasks_ge_5']:2d}/{o['total_tasks']:<2d} | "
                    f"idx>=1: {o['index_tasks_ge_1']:2d}/{o['total_tasks']:<2d} | {o['title']}"
                )
        return

    raise SystemExit("Pass --family <name>, --soc <code>, or --occupation <title>.")


def cmd_map(args: argparse.Namespace) -> None:
    snap = load_snapshot()
    query_parts: list[str] = []
    input_notes: list[str] = []

    if args.describe:
        query_parts.append(args.describe)
        input_notes.append("User description provided.")
    if args.measure_json:
        for mj in args.measure_json:
            txt, notes = extract_signals_from_measure_json(Path(mj))
            query_parts.append(txt)
            input_notes.extend(notes)
    if args.path:
        for p in args.path:
            txt, notes = extract_signals_from_path(Path(p))
            query_parts.append(txt)
            input_notes.extend(notes)

    explicit_socs = [s.strip() for s in (args.soc or "").split(",") if s.strip()]
    if not query_parts and not explicit_socs:
        raise SystemExit("Provide at least one of --describe, --measure-json, --path, or --soc.")

    query = " ".join(query_parts)
    idx = BM25Index(snap)
    res = idx.score_query(query, explicit_socs=explicit_socs, top_occs=args.top_occs, top_tasks=args.top_tasks)

    fam_by_name = {f["name"]: f for f in snap["families"]}
    bench_by_name = {b["name"]: b for b in snap["benchmarks"]}

    mapped_occs = []
    matched_families: Counter[str] = Counter()
    competing_benchmarks: set[str] = set()

    for code, sc in res["ranked_occupations"]:
        o = snap["occupations"][code]
        fam = fam_by_name[o["family"]]
        matched_families[o["family"]] += 1
        for bm in fam["domain_benchmarks"]:
            competing_benchmarks.add(bm)
        mapped_occs.append({
            "soc_code": code,
            "title": o["title"],
            "family": o["family"],
            "relevance_score": round(sc, 3),
            "status": o["status"],
            "total_tasks": o["total_tasks"],
            "index_tasks_ge_5": o["index_tasks_ge_5"],
            "index_tasks_ge_1": o["index_tasks_ge_1"],
            "apex_tasks_ge_5": o["apex_tasks_ge_5"],
            "uncovered_tasks_at_5": o["uncovered_tasks_at_5"],
            "zero_prompt_tasks": o["zero_prompt_tasks"],
            "coverage_share_at_5": o["coverage_share_at_5"],
            "family_benchmarks": fam["domain_benchmarks"],
        })

    mapped_tasks = []
    for sc, code, tidx in res["ranked_tasks"]:
        o = snap["occupations"][code]
        t = o["tasks"][tidx - 1]
        mapped_tasks.append({
            "soc_code": code,
            "occupation": o["title"],
            "family": o["family"],
            "task_index": t["idx"],
            "task": t["task"],
            "index_prompts": t["index_prompts"],
            "apex_prompts": t["apex_prompts"],
            "status": t["status"],
            "relevance_score": round(sc, 3),
        })

    n_mapped = len(mapped_tasks)
    n_cov = sum(1 for t in mapped_tasks if t["status"] == "covered")
    n_sparse = sum(1 for t in mapped_tasks if t["status"] == "sparse")
    n_zero = sum(1 for t in mapped_tasks if t["status"] == "uncovered")
    uncov_share_5 = (n_sparse + n_zero) / n_mapped if n_mapped else 1.0
    zero_share = n_zero / n_mapped if n_mapped else 1.0
    verdict, verdict_text = verdict_for_gap(uncov_share_5, zero_share)

    competing_details = [bench_by_name[n] for n in sorted(competing_benchmarks) if n in bench_by_name]

    payload = {
        "tool": "benchmark-map",
        "version": VERSION,
        "generated_at_utc": datetime.now(tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source_snapshot": snap["meta"],
        "label": args.label,
        "inputs_summary": input_notes,
        "query_terms": res["query_terms"],
        "gap_summary": {
            "verdict": verdict,
            "verdict_explanation": verdict_text,
            "mapped_leaf_tasks": n_mapped,
            "covered_ge_5_prompts": n_cov,
            "sparse_1_to_4_prompts": n_sparse,
            "uncovered_0_prompts": n_zero,
            "uncovered_share_at_5_prompts": round(uncov_share_5, 4),
            "zero_prompt_share": round(zero_share, 4),
            "competing_domain_benchmarks_count": len(competing_details),
        },
        "matched_families": [
            {
                "family": fn,
                "matched_occupations": cnt,
                "family_occ_coverage_at_5": fam_by_name[fn]["occupation_coverage_share_at_5"],
                "family_task_coverage_at_5": fam_by_name[fn]["task_coverage_share_at_5"],
                "domain_benchmarks": fam_by_name[fn]["domain_benchmarks"],
            }
            for fn, cnt in matched_families.most_common()
        ],
        "mapped_occupations": mapped_occs,
        "mapped_leaf_tasks": mapped_tasks,
        "competing_benchmarks": competing_details,
    }

    # Build rich Markdown report
    md: list[str] = [
        f"# Benchmark Map Analysis — {args.label}",
        "",
        f"Mapped offline against **Mercor's US Benchmark Map** (`{snap['meta']['counts']['benchmarks']}` benchmarks · "
        f"`{snap['meta']['counts']['families']}` O*NET 30.0 families · `{snap['meta']['counts']['occupations_total']}` occupations · "
        f"`{snap['meta']['counts']['tasks_total']:,}` leaf tasks). Independent open-source tool by October; not affiliated with Mercor.",
        "",
        "## 1. Whitespace & Lab-Value Verdict",
        "",
        f"> **`{verdict}`** — {verdict_text}",
        "",
        "| metric | value |",
        "|---|---:|",
        f"| Mapped innermost O*NET leaf tasks | **{n_mapped}** |",
        f"| Uncovered (0 prompts in all 29 benchmarks) | **{n_zero}** ({fmt_pct(n_zero, n_mapped)}) |",
        f"| Sparse (1–4 prompts, below Mercor's 5-prompt bar) | **{n_sparse}** ({fmt_pct(n_sparse, n_mapped)}) |",
        f"| Covered (>=5 prompts) | **{n_cov}** ({fmt_pct(n_cov, n_mapped)}) |",
        f"| Competing domain benchmarks in Mercor's 29-index | **{len(competing_details)}** |",
        "",
        "## 2. Matched O*NET Job Families",
        "",
        "| job family | matched occs | family occ coverage (>=5) | family task coverage (>=5) | domain benchmarks in index |",
        "|---|---:|---:|---:|---|",
    ]
    for mf in payload["matched_families"]:
        md.append(
            f"| {mf['family']} | {mf['matched_occupations']} | {mf['family_occ_coverage_at_5']*100:.1f}% | "
            f"{mf['family_task_coverage_at_5']*100:.1f}% | {', '.join(mf['domain_benchmarks']) or 'NONE'} |"
        )

    md += [
        "",
        "## 3. Matched O*NET Occupations (SOC Level)",
        "",
        "| SOC | occupation | family | status | tasks covered (>=5) | tasks >=1 | zero-prompt tasks | APEX >=5 |",
        "|---|---|---|---|---:|---:|---:|---:|",
    ]
    for o in mapped_occs:
        md.append(
            f"| `{o['soc_code']}` | {o['title']} | {o['family']} | `{o['status']}` | "
            f"{o['index_tasks_ge_5']}/{o['total_tasks']} ({o['coverage_share_at_5']*100:.0f}%) | "
            f"{o['index_tasks_ge_1']}/{o['total_tasks']} | {o['zero_prompt_tasks']}/{o['total_tasks']} | {o['apex_tasks_ge_5']} |"
        )

    md += [
        "",
        "## 4. Innermost Leaf O*NET Tasks — Uncovered & Sparse Gaps (Highest Scarcity)",
        "",
        "| status | SOC | occupation | idx prompts | apex | innermost O*NET 30.0 leaf task |",
        "|---|---|---|---:|---:|---|",
    ]
    uncov_tasks = [t for t in mapped_tasks if t["status"] != "covered"]
    for t in uncov_tasks[:25]:
        md.append(
            f"| `{t['status']}` | `{t['soc_code']}` | {t['occupation']} | {t['index_prompts']} | {t['apex_prompts']} | {t['task']} |"
        )
    if not uncov_tasks:
        md.append("| *(none)* | — | — | — | — | All top mapped leaf tasks already have >=5 prompts. |")

    md += [
        "",
        "## 5. Innermost Leaf O*NET Tasks — Already Covered (>=5 Prompts)",
        "",
        "| SOC | occupation | idx prompts | apex | innermost O*NET 30.0 leaf task |",
        "|---|---|---:|---:|---|",
    ]
    cov_tasks = [t for t in mapped_tasks if t["status"] == "covered"]
    for t in cov_tasks[:15]:
        md.append(
            f"| `{t['soc_code']}` | {t['occupation']} | {t['index_prompts']} | {t['apex_prompts']} | {t['task']} |"
        )
    if not cov_tasks:
        md.append("| *(none)* | — | — | — | Zero top mapped leaf tasks meet Mercor's 5-prompt coverage threshold. |")

    md += [
        "",
        "## 6. Competing Benchmarks in Your Domains (from Mercor's 29-Benchmark Index)",
        "",
        "| benchmark | released | institution | public tasks | grading | domains |",
        "|---|---|---|---:|---|---|",
    ]
    for b in competing_details:
        md.append(
            f"| [{b['name']}]({b['link']}) | {b['released']} | {b['institution']} | {b['public_tasks']} | {b['grading']} | {', '.join(b['families'])} |"
        )
    if not competing_details:
        md.append("| **NONE** | — | — | — | — | No domain-specific benchmark in Mercor's 29-index covers these families (only 3 broad benchmarks exist). |")

    md += [
        "",
        "---",
        "*Source data: Mercor US Benchmark Map (https://www.mercor.com/research/labor-index/benchmark-map/) & US DOL O*NET 30.0.*",
        "",
    ]

    report_md = "\n".join(md)

    if args.out:
        out_dir = Path(args.out)
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "benchmark_map_result.json").write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        (out_dir / "benchmark_map_report.md").write_text(report_md, encoding="utf-8")
        with (out_dir / "mapped_leaf_tasks.csv").open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(
                f,
                fieldnames=["soc_code", "occupation", "family", "task_index", "status", "index_prompts", "apex_prompts", "relevance_score", "task"],
            )
            w.writeheader()
            w.writerows(mapped_tasks)
        if args.emit_llm_packet:
            # Mercor/Wang et al. structured candidate packet for second-pass agent refinement
            packet = {
                "instructions": (
                    "Act as an occupational mapper following O*NET 30.0 leaf-task mapping rules: "
                    "select all truly matching leaf paths in candidate_paths, choose one primary_mapping, "
                    "and return mapping_status='no_mapping' if none genuinely align. Never force a path."
                ),
                "dataset_label": args.label,
                "inputs_summary": input_notes,
                "candidate_occupations": [
                    {
                        "soc_code": o["soc_code"],
                        "title": o["title"],
                        "family": o["family"],
                        "tasks": snap["occupations"][o["soc_code"]]["tasks"],
                    }
                    for o in mapped_occs[:6]
                ],
            }
            (out_dir / "llm_mapping_packet.json").write_text(json.dumps(packet, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Verdict: {verdict} | Uncovered (>=5 bar): {n_sparse + n_zero}/{n_mapped} ({fmt_pct(n_sparse + n_zero, n_mapped)}) | Zero prompts: {n_zero}/{n_mapped}")
        print(f"Wrote {out_dir / 'benchmark_map_report.md'}, {out_dir / 'benchmark_map_result.json'}, and {out_dir / 'mapped_leaf_tasks.csv'}")
    else:
        print(report_md)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="benchmark-map", description="Map any dataset onto Mercor's US Benchmark Map down to innermost O*NET 30.0 leaf tasks.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_ov = sub.add_parser("overview", help="Show coverage table across all 22 O*NET job families")
    p_ov.add_argument("--sort", choices=("occupations", "coverage", "gap"), default="coverage")
    p_ov.add_argument("--only-uncovered", action="store_true", help="Show only the 6 families with 0 covered occupations")
    p_ov.set_defaults(func=cmd_overview)

    p_bm = sub.add_parser("benchmarks", help="List all 29 benchmarks in Mercor's index")
    p_bm.add_argument("--family", default=None)
    p_bm.add_argument("--grading", default=None)
    p_bm.add_argument("--json", action="store_true")
    p_bm.set_defaults(func=cmd_benchmarks)

    p_dr = sub.add_parser("drill", help="Drill into any job family, SOC code, or occupation down to innermost leaf tasks")
    p_dr.add_argument("--family", default=None)
    p_dr.add_argument("--soc", default=None)
    p_dr.add_argument("--occupation", default=None)
    p_dr.add_argument("--only-uncovered", action="store_true")
    p_dr.add_argument("--limit", type=int, default=3)
    p_dr.set_defaults(func=cmd_drill)

    p_mp = sub.add_parser("map", help="Map any dataset description, local folder, or measure.json onto innermost O*NET leaf tasks")
    p_mp.add_argument("--label", default="dataset", help="Short label for this dataset")
    p_mp.add_argument("--describe", default=None, help="Plain-language description of the data, workflow, or domain")
    p_mp.add_argument("--measure-json", action="append", help="Path to measure.json from measure-data/code/disk/machine/art/studio")
    p_mp.add_argument("--path", action="append", help="Local folder/file to inspect read-only (extensions & headers only)")
    p_mp.add_argument("--soc", default=None, help="Optional comma-separated O*NET SOC codes to include explicitly")
    p_mp.add_argument("--top-occs", type=int, default=12)
    p_mp.add_argument("--top-tasks", type=int, default=40)
    p_mp.add_argument("--out", default=None, help="Output directory for report.md, result.json, and mapped_leaf_tasks.csv")
    p_mp.add_argument("--emit-llm-packet", action="store_true", help="Also emit llm_mapping_packet.json for agentic second-pass reranking")
    p_mp.set_defaults(func=cmd_map)

    args = ap.parse_args(argv)
    args.func(args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
