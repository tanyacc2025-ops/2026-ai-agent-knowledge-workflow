# 2026 AI Agent 教學知識庫建構與實戰工作流

本專案收錄一套完整的 **AI Agent 自動化知識庫建構工作流**：從 YouTube 頻道篩選教學影片、批次下載多語言字幕轉為 Markdown、建立本地 SQLite 檢索資料庫與目錄索引，到協助教師處理教學檔案、填寫表單與撰寫年度課程計畫。

---

## 🤖 給其他 AI Agent 使用（一鍵複製流程）

若您希望讓其他 AI Agent（如 Google AntiGravity、Claude Code、OpenAI Codex、OpenCode）依照本專案的流程自動建構知識庫，請直接提供本 Repo 網址並輸入：

```text
請讀取本專案中的 AGENT_WORKFLOW.md，並完全依照其中定義的五大階段標準作業程序（SOP），為我建構教學影片字幕知識庫與支援教學檔案處理。
```

完整操作手冊請參閱：📄 [**AGENT_WORKFLOW.md**](AGENT_WORKFLOW.md)

---

## 快速開始

```powershell
# 1. 建立並啟用虛擬環境 (建議使用 uv)
uv venv .venv
.\.venv\Scripts\Activate.ps1

# 2. 安裝依賴與更新 yt-dlp
pip install -r requirements.txt
python -m pip install -U yt-dlp

# 3. 執行一鍵字幕下載、補齊佔位與資料庫索引工作流
powershell -ExecutionPolicy Bypass -File ".\workflow\build_subtitle_db.ps1"
```

---

## 專案目錄結構

```text
2026 AI_agent/
├─ AGENT_WORKFLOW.md             # 給其他 AI Agent 閱讀的完整知識庫建構 SOP
├─ AGENTS.md                     # 專案開發規範與資安準則
├─ README.md                     # 本專案說明文件
├─ handoff.md                    # 專案進度交接筆記
├─ ids.txt                       # 目標 YouTube 影片 ID 清單
├─ download_subtitles.ps1        # 多語言字幕批次下載與 Markdown 轉換腳本
├─ download_and_convert.ps1      # 單支影片下載與轉檔腳本
├─ workflow/
│  └─ build_subtitle_db.ps1      # 一鍵執行下載 -> 補佔位 -> 建索引工作流
├─ scripts/
│  └─ index_transcripts.py       # 匯入 SQLite (transcripts.db) 與產生 catalog.md
├─ subtitles/                    # 下載與轉換後的字幕檔案目錄
├─ src/                          # Python Agent 原型程式碼
├─ tests/                        # 單元測試
└─ requirements.txt              # Python 依賴套件
```

---

## 資安與版控說明

- 所有金鑰、Token 與 `.env` 均已透過 `.gitignore` 排除，嚴禁提交至公開儲存庫。
- 大型影音檔案（`.mp4`、`.webm`）與本機生成的 SQLite 資料庫（`.db`）預設亦列入 `.gitignore`。
