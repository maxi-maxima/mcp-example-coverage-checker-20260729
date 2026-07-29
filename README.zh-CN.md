# MCP 示例覆盖检查器

Finds MCP tools that ship without examples and reports the coverage gap before a schema becomes unreadable.

## 解决的痛点
MCP tool catalogs often publish schemas but skip usage examples, which makes agent tool discovery slower and more error-prone.

## 为什么现在值得做
HN discussions about MCP token costs and the rapid spread of MCP directories make example quality a practical adoption bottleneck.

## 功能
- 读取本地示例文件或标准输入。
- 不调用外部 API，输出稳定可复现。
- 适合 CI、cron、AI agent 工作流和交接场景。

## 安装
```bash
python -m venv .venv
. .venv/Scripts/activate  # Windows Git Bash
pip install -e .
```

## 运行
```bash
python mcp_example_coverage_checker.py examples/input.json
python mcp_example_coverage_checker.py examples/input.json --format markdown
python mcp_example_coverage_checker.py examples/input.json --min-coverage 0.75
python -m unittest discover -s tests -v
```

## 示例输入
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

## 示例输出
```text
{
  "coverage": 0.5,
  "missing_examples": ["review"]
}
```

## 路线图
- Validate tool examples against schemas.
- Emit SARIF for CI annotations.
- Support directory scans over multiple manifests.

## 许可证
MIT
