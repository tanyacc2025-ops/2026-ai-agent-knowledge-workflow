# AI Agent Python Project

此專案用於開發 AI Agent，採用 Python 作為主要語言，支援 LangChain、LlamaIndex 或自行實作 Agent 邏輯。

## 目標
- 建立可擴充的 Agent 框架
- 支援自訂工具與記憶體
- 提供完整的開發、測試與部署工作流程

## 快速開始
```powershell
# 建立虛擬環境 (建議使用 uv)
uv venv .venv
.\.venv\Scripts\Activate.ps1

# 安裝依賴
pip install -r requirements.txt

# 執行範例
python -m src.main
```

## 目錄結構
```
AI_agent/
├─ src/               # 程式碼入口
│   └─ main.py        # 主模組
├─ requirements.txt   # Python 依賴
├─ .gitignore         # Git 忽略檔案
├─ AGENTS.md          # 全域設定與規範
├─ handoff.md         # 交接資訊
└─ README.md          # 本說明文件
```

## 測試

使用 `pytest` 執行測試：

```powershell
pytest
```
