# AGENTS.md

> 本檔為全域設定（Global Instructions），適用於本機所有專案與工作區。專案目錄下的 `AGENTS.md` 可覆蓋或擴充此設定。

---

## 1. 語言與溝通規範
- **語言偏好**：一律使用**繁體中文（台灣慣用語）**進行對話、註解與文件撰寫。
- **回應風格**：簡明扼要、結構清晰；優先呈現關鍵結論、變更摘要與具體執行結果。
- **連結與引用**：提及檔案路徑時，一律提供可點擊的本地檔案連結（例如 `[檔名](file:///路徑)`）。

## 2. 開發流程規範
- **專案結構**：
  ```
  AI_agent/
  ├─ src/               # 程式碼入口
  │   └─ main.py        # 主模組
  ├─ requirements.txt   # Python 依賴
  ├─ .gitignore         # Git 忽略檔案
  ├─ AGENTS.md          # 全域設定與規範
  ├─ handoff.md         # 交接資訊
  └─ README.md          # 專案說明
  ```
- **虛擬環境**：建議使用 `uv` 建立虛擬環境 (`uv venv .venv`)；若未安裝 `uv`，請先執行 `pip install uv`。
- **依賴安裝**：`pip install -r requirements.txt`。
- **測試與驗證**：在新增功能後，請編寫相應單元測試並在 CI 中執行 (`python -m pytest`)。

## 3. 資安與隱私防護（絕對紅線）
- 禁止硬編碼 API 金鑰、密碼、Token 等機密資訊；請將其放入 `.env`，並確保 `.gitignore` 已忽略。
- Git 版控前請確認 `.env` 或任何憑證檔案未被加入提交。

## 4. 收工（Shutdown）
- 任務完成後，請更新 `handoff.md`，記錄本次成果、未完成項目與後續建議。
- 若專案啟用 Git，請使用繁體中文 Commit 訊息，並推送至遠端儲存庫。
