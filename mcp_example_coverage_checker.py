from __future__ import annotations

import argparse
import json
from pathlib import Path


def load_manifest(raw: str) -> dict:
    data = json.loads(raw)
    if isinstance(data, dict) and "tools" in data:
        return data
    if isinstance(data, list):
        return {"tools": data}
    if isinstance(data, dict) and "tool" in data:
        return {"tools": [data["tool"]]}
    return {"tools": []}


def tool_examples(tool: dict) -> list:
    examples = tool.get("examples") or tool.get("example") or []
    return examples if isinstance(examples, list) else [examples]


def check_coverage(manifest: dict) -> dict:
    tools = manifest.get("tools", [])
    missing, covered, per_tool = [], 0, []
    for tool in tools:
        examples = tool_examples(tool)
        has_examples = bool(examples)
        covered += int(has_examples)
        if not has_examples:
            missing.append(tool.get("name", "<unnamed>"))
        per_tool.append({"name": tool.get("name", "<unnamed>"), "example_count": len(examples), "has_examples": has_examples})
    total = len(tools)
    return {"total_tools": total, "tools_with_examples": covered, "coverage": round(covered / total if total else 1.0, 3), "missing_examples": missing, "per_tool": per_tool}


def render_text(report: dict) -> str:
    lines = [f"coverage: {report['coverage']}", f"tools_with_examples: {report['tools_with_examples']} / {report['total_tools']}"]
    if report["missing_examples"]:
        lines.append("missing_examples:")
        lines.extend(f"- {name}" for name in report["missing_examples"])
    return "\n".join(lines)


def render_markdown(report: dict) -> str:
    status = "✅ Pass" if not report["missing_examples"] else "⚠️ Missing examples"
    lines = [
        "# MCP Example Coverage Report",
        "",
        f"**Status:** {status}",
        f"**Coverage:** {report['coverage']:.1%}",
        f"**Tools with examples:** {report['tools_with_examples']} / {report['total_tools']}",
        "",
        "| Tool | Examples | Status |",
        "| --- | ---: | --- |",
    ]
    for tool in report["per_tool"]:
        marker = "✅ covered" if tool["has_examples"] else "❌ missing"
        lines.append(f"| {tool['name']} | {tool['example_count']} | {marker} |")
    if report["missing_examples"]:
        lines.extend(["", "## Missing examples", ""])
        lines.extend(f"- `{name}`" for name in report["missing_examples"])
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Check MCP tool example coverage.")
    parser.add_argument("path", help="manifest json file")
    parser.add_argument("--json", action="store_true", help="emit json")
    parser.add_argument("--format", choices=["text", "json", "markdown"], default="text", help="output format")
    parser.add_argument("--min-coverage", type=float, default=0.0, help="exit 1 when coverage is below this ratio")
    args = parser.parse_args()
    report = check_coverage(load_manifest(Path(args.path).read_text(encoding="utf-8")))
    output_format = "json" if args.json else args.format
    if output_format == "json":
        print(json.dumps(report, ensure_ascii=False, indent=2))
    elif output_format == "markdown":
        print(render_markdown(report))
    else:
        print(render_text(report))
    return 1 if report["coverage"] < args.min_coverage else 0


if __name__ == "__main__":
    raise SystemExit(main())
