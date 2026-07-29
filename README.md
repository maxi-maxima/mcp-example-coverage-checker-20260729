# MCP Example Coverage Checker

Finds MCP tools that ship without examples and reports the coverage gap before a schema becomes unreadable.

## Pain point
MCP tool catalogs often publish schemas but skip usage examples, which makes agent tool discovery slower and more error-prone.

## Why now
HN discussions about MCP token costs and the rapid spread of MCP directories make example quality a practical adoption bottleneck.

## What it does
- Reads a local example file or standard input.
- Produces deterministic output without external API calls.
- Fits CI, cron jobs, and AI-agent workflows.

## Install
```bash
python -m venv .venv
. .venv/Scripts/activate  # Git Bash on Windows
pip install -e .
```

No third-party runtime dependency is required.

## Run
```bash
python mcp_example_coverage_checker.py examples/input.json
python mcp_example_coverage_checker.py examples/input.json --format markdown
python mcp_example_coverage_checker.py examples/input.json --min-coverage 0.75
python -m unittest discover -s tests -v
```

## Example input
```json
{
  "tools": [
    {
      "name": "search",
      "description": "search repositories",
      "examples": [
        "search python"
      ]
    },
    {
      "name": "review",
      "description": "review changes"
    }
  ]
}
```

## Example output
```text
{
  "coverage": 0.5,
  "missing_examples": ["review"]
}
```

## Roadmap
- Validate tool examples against schemas.
- Emit SARIF for CI annotations.
- Support directory scans over multiple manifests.

## License
MIT
