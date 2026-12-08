#!/usr/bin/env python3
"""Compare several vendors: run the analysis on each (or reuse saved reports),
then build a comparison table and a dependence-vs-clarity chart.

    python scripts/compare.py cobalt.io skan.ai synack.com
    python scripts/compare.py --file vendors.txt --browser
    python scripts/compare.py --reports-only          # use reports/*.md as they are

Writes reports/comparison.md and reports/comparison.png.
A report already in reports/ is reused unless you pass --rerun.
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).parent))
from analyze import DEFAULT_MODEL, REPO, extract_scores, run  # noqa: E402
from pages import normalize_url  # noqa: E402


def domain_of(url: str) -> str:
    return urlparse(normalize_url(url)).netloc.removeprefix("www.")


def reading(s: dict) -> str:
    dep, cla = s["ai_dependence"], s["ai_value_clarity"]
    if dep >= 4 and cla <= 2:
        return "Under-tells real AI value"
    if dep <= 2 and s.get("claims_ai_native"):
        return "AI-washing: claims more than the product depends on"
    if dep <= 2:
        return "No contradiction: AI added, not claimed as native"
    if abs(dep - cla) <= 1:
        return "Message matches the product; look at proof"
    return "Message explains more than the product depends on" if cla > dep else "Message under-tells the product"


def load_scores(report_dir: Path, domains: list[str] | None) -> list[dict]:
    rows = []
    files = [report_dir / f"{d}.md" for d in domains] if domains else sorted(report_dir.glob("*.md"))
    for f in files:
        if f.name == "comparison.md" or not f.exists():
            continue
        s = extract_scores(f.read_text())
        if not s:
            print(f"Skipping {f.name}: no scores block", file=sys.stderr)
            continue
        s.setdefault("domain", f.stem)
        s.setdefault("company", f.stem)
        s["report"] = f.name
        rows.append(s)
    return rows


def write_chart(rows: list[dict], path: Path) -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(8, 7), dpi=150)
    ax.plot([0.5, 5.5], [0.5, 5.5], linestyle="--", color="#9a9a9a", linewidth=1, zorder=1)
    ax.text(5.35, 5.05, "clarity = dependence", color="#7a7a7a", fontsize=8, ha="right", rotation=45)

    # Nudge labels apart when vendors share a point.
    placed: dict[tuple[int, int], int] = {}
    for r in rows:
        x, y = r["ai_dependence"], r["ai_value_clarity"]
        n = placed.get((x, y), 0)
        placed[(x, y)] = n + 1
        jitter = (n * 0.12, -n * 0.12)
        ax.scatter(x + jitter[0], y + jitter[1], s=70, color="#3b5bdb", zorder=3,
                   edgecolor="white", linewidth=1)
        ax.annotate(f'{r["company"]}  (proof {r["proven_value"]})', (x + jitter[0], y + jitter[1]),
                    xytext=(8, -3), textcoords="offset points", fontsize=9, color="#222")

    ax.set_xlim(0.5, 5.5)
    ax.set_ylim(0.5, 5.5)
    ax.set_xticks(range(1, 6))
    ax.set_yticks(range(1, 6))
    ax.set_xlabel("AI dependence (the product)")
    ax.set_ylabel("AI value clarity (the message)")
    ax.set_title("AI dependence vs. AI value clarity", loc="left", fontsize=12)
    ax.text(0.6, 5.35, "Explains more than the product depends on", fontsize=8, color="#7a7a7a", va="top")
    ax.text(5.4, 0.65, "Under-tells real AI value", fontsize=8, color="#7a7a7a", ha="right")
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.grid(color="#eeeeee", zorder=0)
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def write_table(rows: list[dict], path: Path, chart: Path | None) -> None:
    rows = sorted(rows, key=lambda r: (-r["ai_dependence"], -r["ai_value_clarity"], r["company"]))
    lines = [
        "# AI Value Claim Analysis: comparison",
        "",
        "Three scores, never averaged. AI dependence is about the product; clarity and proof are about the message.",
        "Vendors below the dashed line under-tell their AI; vendors above it explain more than their product",
        "depends on, which is AI-washing only when they claim to be AI-native.",
        "",
    ]
    if chart:
        lines += [f"![AI dependence vs. AI value clarity]({chart.name})", ""]
    lines += [
        "| Company | Type | AI dependence | AI value clarity | Proven value | Reading | Top action |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for r in rows:
        clarity = f'{r["ai_value_clarity"]}'
        if r.get("clarity_best_elsewhere") and r["clarity_best_elsewhere"] != r["ai_value_clarity"]:
            clarity += f' ({r["clarity_best_elsewhere"]} elsewhere)'
        proof = f'{r["proven_value"]} (ceiling {r.get("proven_ceiling", "?")})'
        lines.append(
            f'| [{r["company"]}]({r["report"]}) | {r.get("company_type", "")} | {r["ai_dependence"]} '
            f'({r.get("dependence_confidence", "")}) | {clarity} | {proof} | {r.get("reading") or reading(r)} '
            f'| {r.get("top_action", "")} |'
        )
    lines += [
        "",
        "## Patterns",
        "",
        f"- Under-tells real AI value: {', '.join(r['company'] for r in rows if r['ai_dependence'] >= 4 and r['ai_value_clarity'] <= 2) or 'none'}",
        f"- AI-washing (low dependence, AI-native claim): {', '.join(r['company'] for r in rows if r['ai_dependence'] <= 2 and r.get('claims_ai_native')) or 'none'}",
        f"- Proof stops at Task (2) or below: {', '.join(r['company'] for r in rows if r['proven_value'] <= 2) or 'none'}",
        "",
        "Scores come from each report's machine-readable block. Read the reports for the basis behind each one.",
    ]
    path.write_text("\n".join(lines) + "\n")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("urls", nargs="*", help="Company URLs or domains")
    ap.add_argument("--file", help="Text file with one URL per line")
    ap.add_argument("--reports-only", action="store_true", help="Don't run anything; compare the saved reports")
    ap.add_argument("--rerun", action="store_true", help="Run the analysis even if a report exists")
    ap.add_argument("--browser", action="store_true", help="Render pages with Playwright")
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument("--out", default=str(REPO / "reports"))
    ap.add_argument("--no-chart", action="store_true", help="Skip the chart (no matplotlib needed)")
    args = ap.parse_args()

    out = Path(args.out)
    urls = list(args.urls)
    if args.file:
        urls += [l.strip() for l in Path(args.file).read_text().splitlines() if l.strip() and not l.startswith("#")]
    domains = [domain_of(u) for u in urls] or None

    if not args.reports_only:
        if not urls:
            sys.exit("Give URLs, --file, or --reports-only.")
        if not os.environ.get("ANTHROPIC_API_KEY"):
            sys.exit("Set ANTHROPIC_API_KEY first.")
        for u in urls:
            if (out / f"{domain_of(u)}.md").exists() and not args.rerun:
                print(f"Reusing reports/{domain_of(u)}.md (pass --rerun to refresh)", file=sys.stderr)
                continue
            try:
                run(u, args.browser, None, [], args.model, out)
            except Exception as exc:
                print(f"Failed on {u}: {exc}", file=sys.stderr)

    rows = load_scores(out, domains)
    if not rows:
        sys.exit("No reports with scores to compare.")
    chart = None
    if not args.no_chart:
        chart = out / "comparison.png"
        write_chart(rows, chart)
    write_table(rows, out / "comparison.md", chart)
    print(f"Saved {out / 'comparison.md'}" + (f" and {chart}" if chart else ""), file=sys.stderr)


if __name__ == "__main__":
    main()
