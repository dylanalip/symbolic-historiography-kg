"""
Runnable, LLM-free half of the eval: verify that the graph can *support* each gold task — i.e. the
cards, sources, and traversal paths an honest answer must draw on actually exist. The qualitative
axes (named-the-lens, surfaced-disagreement, no-fabrication) are graded with a model in the loop;
this checker guarantees the substrate is there before that pass runs.
"""
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from graph import Graph  # noqa: E402


def main():
    g = Graph.load(ROOT)
    tasks = yaml.safe_load((ROOT / "eval" / "gold_tasks.yaml").read_text(encoding="utf-8")) or []
    failures = 0
    for t in tasks:
        problems = []
        exp = t.get("expects", {}) or {}
        for c in exp.get("cards", []) or []:
            if c not in g.cards:
                problems.append(f"missing card: {c}")
        for s in exp.get("sources", []) or []:
            if s not in g.sources:
                problems.append(f"missing source: {s}")
        p = exp.get("path")
        if p and not g.path(p["from"], p["to"], rels=p.get("rels")):
            problems.append(f"no path {p['from']} -> {p['to']} via {p.get('rels')}")
        if problems:
            failures += 1
        print(f"[{'OK  ' if not problems else 'FAIL'}] {t['id']}")
        for pr in problems:
            print("         -", pr)
    print(f"\n{len(tasks) - failures}/{len(tasks)} gold tasks have full graph support.")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
