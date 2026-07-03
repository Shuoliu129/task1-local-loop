# 任务一：本地抓取 + 日志驱动 AI 修复闭环

验证目标：抓取失败 → 读 log → AI 判断错误类型 → 修改代码/配置 → 重跑验证。

## 目录约定

| 路径 | 用途 |
|------|------|
| `scrapers/` | 抓取脚本（AI 可修改） |
| `config/` | 代理等运行配置（AI 可修改） |
| `logs/` | 运行日志（只读，AI 从这里诊断） |
| `scripts/run_scraper.py` | 统一运行入口，stdout/stderr 写入 log |
| `prompts/` | 沉淀有效的修复提示词 |

## 快速开始

```bash
# 1. 安装依赖
pip install requests

# 2. 运行抓取（当前代理故意配错，预期失败）
python scripts/run_scraper.py quotes_toscrape

# 3. 查看日志
cat logs/quotes_toscrape/latest.log

# 4. 让 AI 读 log 并修复（见下方提示词模板）
```

## 测试场景

当前默认场景：**故意错误代理**。运行后 log 中应出现 `ProxyError` / `Connection refused` 等，AI 应改 `config/proxy.json` 而非改解析逻辑。

修复后再次运行：

```bash
python scripts/run_scraper.py quotes_toscrape
```

成功时 log 末尾会有 `SUCCESS` 和抓取到的 quote 数量。

## 提示词模板（任务一）

复制到 Cursor 对话，或 `@scraper-log-fix` 触发 Skill：

```text
请读取 task1-local-loop/logs/quotes_toscrape/latest.log，
对照 task1-local-loop/scrapers/quotes_toscrape.py 和 task1-local-loop/config/proxy.json，
判断失败原因是代理问题还是代码问题，只修改必要文件，然后重新运行验证。
```
# task1-local-loop
