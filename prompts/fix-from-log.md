# 任务一：读 log 自动修复提示词（初版）

## 场景 A — 代理故意配错（默认）

```text
请执行 task1-local-loop 本地闭环修复：

1. 读取 task1-local-loop/logs/quotes_toscrape/latest.log
2. 读取 task1-local-loop/scrapers/quotes_toscrape.py
3. 读取 task1-local-loop/config/proxy.json
4. 根据 log 判断失败类型：
   - PROXY_ERROR / CONNECTION_ERROR → 改 config/proxy.json（禁用代理或修正地址）
   - CODE_ERROR / 解析失败 → 改 scrapers/ 下对应脚本
5. 只改必要文件，说明判断依据
6. 运行：python task1-local-loop/scripts/run_scraper.py quotes_toscrape
7. 确认 log 中出现 [SUCCESS]
```

## 场景 B — 代码故意写错（后续可测）

把 `quotes_toscrape.py` 里选择器改成 `span.wrong-selector`，再运行一次，用同一套提示词，AI 应改代码而非代理。

## 记录区

| 日期 | 场景 | 是否修复成功 | 备注 |
|------|------|-------------|------|
| （待填） | 错误代理 | | |
