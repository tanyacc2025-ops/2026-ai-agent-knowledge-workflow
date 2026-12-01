# 專案工作藍圖 (Agents Blueprint)

本檔案記錄 **AI Agent Python 專案** 的開發藍圖、里程碑與待辦項目，供團隊在不同階段快速對齊。

---

## 📌 目標
1. 建立可擴充的 AI Agent 框架（支援 LangChain、LlamaIndex、客製工具與記憶體）。
2. 提供完整開發、測試、CI、部署工作流程。
3. 以 GitHub Actions 自動化測試，確保程式品質。
4. 支援遠端部署（Docker、Cloudflare Workers、或其他即時服務）。

---

## 🗓️ 里程碑
| 週次 | 里程碑 | 產出物 |
|------|--------|--------|
| **Week 1** | 環境建置 | 虛擬環境、依賴安裝、Git 初始化 |
| **Week 2** | 基礎框架 | `BaseAgent` 抽象類別、`LangChainEchoAgent` 示例 |
| **Week 3** | 測試與 CI | `pytest` 測試套件、GitHub Actions CI workflow |
| **Week 4** | 功能擴充 | 整合 LlamaIndex、向量資料庫、工具集合 |
| **Week 5** | 部署腳本 | Dockerfile、Cloudflare Workers `wrangler.toml`、CI 部署流程 |
| **Week 6** | 文件與示例 | 完整 README、使用手冊、範例 Jupyter Notebook |

---

## ✅ 已完成事項
- ✅ 建立專案目錄結構與 `README.md`、`AGENTS.md`、`handoff.md`。
- ✅ 完成虛擬環境與依賴安裝（`uv venv .venv`、`pip install -r requirements.txt`）。
- ✅ 撰寫測試框架 (`tests/` + `test_agent.py`) 並加入 README 測試指令。
- ✅ 實作 `src/agent.py` 原型（`BaseAgent` + `LangChainEchoAgent`）。
- ✅ 初始化 Git、首次 commit。
- ✅ 新增 GitHub Actions CI 工作流 (`.github/workflows/ci.yml`)。

---

## 🚧 待完成事項
- [ ] 設定遠端 GitHub Repository 並推送目前的提交。
- [ ] 為 `LangChainEchoAgent` 加入更完整的 LangChain chain（工具、記憶體、RAG）。
- [ ] 整合 LlamaIndex（文件索引、向量檢索）。
- [ ] 撰寫部署腳本：Dockerfile、Cloudflare Workers `wrangler.toml`、CI 部署步驟。
- [ ] 撰寫使用手冊與範例 Notebook（說明如何擴充 Agent、執行測試、部署）。

---

## 📎 相關文件
- [README.md](file:///c:/2026%20AI_agent/README.md)
- [AGENTS.md](file:///c:/2026%20AI_agent/AGENTS.md)
- [handoff.md](file:///c:/2026%20AI_agent/handoff.md)
- [src/agent.py](file:///c:/2026%20AI_agent/src/agent.py)
- [.github/workflows/ci.yml](file:///c:/2026%20AI_agent/.github/workflows/ci.yml)

---

> **備註**：此藍圖文件以繁體中文撰寫，適用於日後 sprint 回顧與規劃，請隨時更新里程碑與待辦項目。