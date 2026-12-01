# AI Agent 知識庫建構與教學實戰工作流手冊 (`AGENT_WORKFLOW.md`)

> **[給 AI Agent 的系統指令 / System Directive for AI Agents]**
> 本文件是專為 AI Agent（如 Google AntiGravity、Claude Code、OpenAI Codex、OpenCode）設計的標準作業程序（SOP）。
> 當使用者把本 GitHub Repository 提供給你，並指示你「依照本流程建構教學影片知識庫」時，請**嚴格依序執行**以下五個階段，在本地建立可檢索的 Markdown 字幕庫、SQLite 資料庫與三層知識庫，並支援教學檔案處理與課程計畫撰寫。

---

## 工作流總覽

```mermaid
flowchart TD
    S0["階段 0：環境初始化<br>(uv / Python / yt-dlp / Deno / FFmpeg)"] --> S1["階段 1：目標頻道篩選與清單建置<br>(產生網址清單 / ids.txt / 分類目錄)"]
    S1 --> S2["階段 2：多語言字幕批次萃取<br>(download_subtitles.ps1 → subtitles/*.md)"]
    S2 --> S3["階段 3：本地資料庫與索引建置<br>(build_subtitle_db.ps1 → transcripts.db + catalog.md)"]
    S3 --> S4["階段 4：三層第二大腦知識庫與維護<br>(01_Clipping / 02_創作庫 / 03_知識庫)"]
    S4 --> S5["階段 5：智慧教學應用落地<br>(查答案附網址 / 課程計畫 / OMML考卷 / 表單填寫)"]
```

---

## 階段 0：前置環境檢查與工具安裝

Agent 開始作業前，必須先檢查並確認使用者電腦具備以下工具（建議優先使用 `uv` 管理 Python 虛擬環境）：

1. **建立並啟用虛擬環境（Windows PowerShell）**
   ```powershell
   uv venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
2. **更新 `yt-dlp` 至最新版本**（避免 YouTube 規則變動導致抓不到字幕）
   ```powershell
   .\.venv\Scripts\python.exe -m pip install -U yt-dlp
   ```
3. **安裝 JavaScript Runtime（`Deno`）**（解決 `yt-dlp` 的 `No supported JavaScript runtime could be found` 警告）
   ```powershell
   powershell -Command "iwr https://deno.land/x/install/install.ps1 -useb | iex"
   ```
   > 確認 `$env:USERPROFILE\.deno\bin` 已加入執行時的 `PATH`。
4. **確認 `FFmpeg` 可用**（用於影音合併與字幕格式轉換）
   ```powershell
   ffmpeg -version
   ```
5. **教學文件處理必裝 Python 套件**（若使用者後續需要處理 Word、畫圖、轉檔）：
   - `python-docx`（產出 Word 試卷、課程計畫與表單，支援 `OMML` 數學公式）
   - `matplotlib`（繪製數學／幾何題目配圖）
   - `markitdown`（文件轉 Markdown）

---

## 階段 1：目標頻道影片篩選與清單建置

當使用者指定一個 YouTube 頻道（例如三師爸 Sense Bar `https://www.youtube.com/@sensebar`）與主題關鍵字（例如 `Claude`、`Codex`、`AntiGravity`、`OpenCode`、`AI Agent`）：

1. **抓取頻道影片清單並依關鍵字篩選**（使用 `yt-dlp --flat-playlist --dump-json` 或等效安全工具，僅取中繼資料，不下載影片本體）。
2. **產出三種用途的清單**：
   - **純網址換行清單**（方便使用者直接貼入 NotebookLM）。
   - **`ids.txt`**：每行一個 YouTube Video ID（供批次字幕腳本讀取）。
   - **分類目錄 `.md` 檔**（例如 `sensebar_ai_agent_videos.md`）：依系列分類（AntiGravity、OpenCode、Codex、Claude Code、AI Agent 基本功與應用），含標題、直接網址與 Video ID。

---

## 階段 2：批次抓取字幕並轉為 Markdown

本 Repo 已內建 [download_subtitles.ps1](download_subtitles.ps1)，Agent 應直接執行或依以下規格執行：

1. **多語言與手動／自動備援順序**：
   依序嘗試語言清單 `en` → `zh-Hant` → `ko` → `ja` → `zh-CN`；每一種語言都先嘗試手動字幕（`--write-sub`），失敗再嘗試自動產生字幕（`--write-auto-sub`），並轉成 `.srt` 格式。
2. **關鍵踩坑避雷（`yt-dlp` 字幕檔名格式）**：
   - `yt-dlp` 輸出字幕時會在檔名自動加上語言代碼，例如 `<videoId>.zh-Hant.srt`，**不會**只叫做 `<videoId>.srt`。
   - 腳本檢查是否下載成功時，務必使用萬用字元 `Get-ChildItem -Filter "${videoId}*.srt"`，否則會誤判為無字幕並重複重試。
3. **轉換為結構化 Markdown 存於 `subtitles/<videoId>.md`**：
   - 檔案開頭附上影片標題、直接 YouTube 網址、`video_id` 與來源說明，下方保留時間戳記與字幕內文（若需進一步去贅字與排版，可再清理成閱讀版與全文版）。
4. **無字幕影片的補救路徑**：
   - 若某部影片在 YouTube 端完全沒有提供任何語言的 CC 或自動字幕：
     - **方案 A（推薦）**：透過 NotebookLM（或 MCP）上傳音訊檔產生完整逐字稿，再清洗寫入 `subtitles/<videoId>.md`。
     - **方案 B（本地轉錄）**：下載純音訊後以 Whisper 模型轉錄。
     - **方案 C（佔位標記）**：若暫不轉錄，先產生含 `No subtitle available` 的佔位 `.md`，確保索引完整。

---

## 階段 3：建立 SQLite 資料庫與總目錄索引

使用本 Repo 內建的自動化流程腳本 [workflow/build_subtitle_db.ps1](workflow/build_subtitle_db.ps1) 與 [scripts/index_transcripts.py](scripts/index_transcripts.py)：

1. **一鍵執行完整建庫工作流**：
   ```powershell
   powershell -ExecutionPolicy Bypass -File ".\workflow\build_subtitle_db.ps1"
   ```
   該腳本會依序完成：
   1. 呼叫 `download_subtitles.ps1` 下載所有缺漏字幕。
   2. 針對仍無字幕的 `ids.txt` 項目補齊佔位 `.md`。
   3. 執行 `scripts/index_transcripts.py`。
2. **資料庫與索引產出**：
   - **`transcripts.db`**（SQLite）：包含資料表 `transcripts(video_id TEXT PRIMARY KEY, title TEXT, content TEXT)`，供關鍵字快速 SQL 檢索（註：`.db` 檔預設不進 Git，於本機生成）。
   - **`catalog.md`**：總導覽索引，將每個 `video_id` 對應至本地字幕檔與 YouTube 網址。

---

## 階段 4：建構三層第二大腦知識庫與維護

若要將零散字幕進一步升級為長期可成長的知識系統（參考三師爸 × Andrej Karpathy 筆記流工作法），Agent 應在知識庫目錄中建立以下結構並定期重整：

```text
KnowledgeBase/
├── 01_Clipping/       # 外部輸入：他人影片逐字稿、網路文章剪藏（保留原始檔不任意覆寫）
├── 02_創作庫/         # 自有資產：自己錄製的教學影片字幕、自編教材
├── 03_知識庫/         # 提煉精華：核心概念卡片，以 [[雙向連結]] 串聯主題
├── Index.md           # 知識庫總導覽樹
└── Log.md             # 每次更新與重整的異動紀錄
```

### 標準清洗格式（YAML Front Matter）
提煉筆記時，在每份 Markdown 檔案頂部加上標準 Metadata：

```yaml
---
title: "影片完整標題"
video_url: "https://www.youtube.com/watch?v=..."
video_id: "YouTube_ID"
author: "講者或頻道名稱"
category: "主題分類（如：AntiGravity / Claude / 教學應用）"
tags: [AI_Agent, 教學應用, 自動化]
summary: "300 字以內核心摘要"
---
```

### 每週知識重整 7 步驟
1. 盤點近 7 天新增於 `01_Clipping/` 與 `02_創作庫/` 的逐字稿。
2. 消化輸入並提取可複用的教學方法與工具技巧。
3. 提煉或更新 `03_知識庫/` 中的主題概念卡片。
4. 健康檢查（Linting）：修復死連結、孤島筆記與前後矛盾內容。
5. 交叉索引（例如將「出段考卷」連結至 `[[OMML數學公式]]` 與 `[[python-docx]]`）。
6. 更新 `Index.md` 與 `Log.md`。
7. 向使用者回報本週知識沉澱摘要。

---

## 階段 5：教學現場應用落地 SOP

知識庫建構完成後，Agent 應具備以下實戰服務能力，且**回答時必須依據知識庫內容並附上明確影片名稱與直接網址**：

### 1. 精準回答學習路徑（嚴禁幻覺）
- 先搜尋本地 `subtitles/` 或 `transcripts.db` 中的實際字幕內容。
- 回覆使用者時，提供**步驟化的操作做法**，以及對應教學影片的**完整名稱**與 **YouTube 直接網址**。

### 2. 撰寫年度／學期領域課程計畫
1. 在硬碟新建專屬專案資料夾（例如 `2026課程計畫`）。
2. 請使用者放入「學校空白課程計畫範本（上、下學期）」與「書商提供的各年段課程計畫檔案」。
3. 指示 Agent 讀取資料夾內全部檔案，將書商進度填入學校範本，**依年段另存新檔**，再依學校需求用自然語言微調。

### 3. 處理各類教學檔案與行政表單
- **精確給路徑**：善用 Windows `Ctrl + Shift + C` 複製檔案或資料夾路徑給 Agent。
- **整理凌亂資料夾**：先讓 Agent 提出分類方案，並把預計刪除的檔案集中移至「待刪除」資料夾，經人類確認後才刪除。
- **自動填表單**：讀取空白 Word/Excel 表單（如講師簡歷、觀議課紀錄表），從個人資料或第二大腦筆記中擷取資訊填入後**另存新檔**。
- **段考出題與排版**：以課本／習作 PDF 為範圍依據、舊試卷為版型範本；數學公式一律使用 Word **`OMML` 格式**，幾何圖形用 Python 繪製後插入 Word 檔。

---

## 核心參考影片導覽（來自本專案已收錄字幕庫）

| 學習／實戰目標 | 影片名稱 | 直接網址 |
| :--- | :--- | :--- |
| **從零認識 Agent 與學習地圖** | AI Agent基本功EP01:用Agent來學習Agent | https://www.youtube.com/watch?v=3s2Q1nViZ1w |
| **權限與全域／專案設定** | AI Agent 基本功 EP02：學習 Agent 必懂的核心觀念與初始化設定 | https://www.youtube.com/watch?v=8nwjYouFJoE |
| **讀檔（複製路徑）、寫程式、上網與出成品** | AI Agent 基本功 EP03：一句話讓 AI 幫你讀檔、寫程式、上網、做出成品 | https://www.youtube.com/watch?v=b8YgyYGjJEU |
| **免費入門（OpenCode）** | OpenCode 從零開始 /一部影片一次教完 /免費入門 AI Agent | https://www.youtube.com/watch?v=hiHkWkvycwA |
| **一鍵寫年度課程領域計畫** | 使用 AI Agent 來幫忙寫年度課程領域計畫 | https://www.youtube.com/watch?v=EnX8PGP1lNM |
| **處理教學檔案、出考卷（OMML）、填表單、整理資料夾** | AntiGravity基本功EP02:備課救星_極速處理教學檔案 | https://www.youtube.com/watch?v=U4C0dGbQtQA |
| **用課本／習作 PDF 生成段考試卷** | AI Agent 放大你的教學能力｜輕鬆生成段考試卷 | https://www.youtube.com/watch?v=upjP25nAbw8 |
| **把固定備課流程打包成 Skill** | Claude基本功EP02 :從入門到精通的 Skills 全攻略 | https://www.youtube.com/watch?v=u3FvQCm5CO4 |
| **NotebookLM 自動化產教材與同步** | Claude基本功EP04 : NotebookLM 進階應用五大情境 | https://www.youtube.com/watch?v=hr6pgjEUFj4 |
| **打造會自動成長的 Obsidian 第二大腦** | Claude基本功EP08 :用 Obsidian 打造 AI 筆記流 | https://www.youtube.com/watch?v=b21TUOL1JdI |

---

## 資安與版控紅線（Agent 必須遵守）

1. **嚴禁將機密提交至公開 Repo**：`.env`、`*.key`、`*.pem`、`credentials.*` 一律列入 `.gitignore`。
2. **排除大型二進位與媒體檔**：`.mp4`、`.webm`、`.mp3`、`.venv/` 與本機生成的 `.db` 檔案不得推送至 GitHub，避免超過單檔 100 MB 限制或造成倉庫膨脹。
3. **個資去識別化**：涉及學生名單、成績或教師個人聯絡資料的表單，不得上傳至公開儲存庫。

---

## 給其他 AI Agent 的一鍵啟動 Prompt 範本

將本 Repo 公開網址貼給任何新的 AI Agent（Claude Code、Codex、AntiGravity、OpenCode），並輸入以下指令即可開始建構知識庫：

```text
請先讀取這個專案中的 AGENT_WORKFLOW.md（與 README.md）。
你現在的角色是「AI Agent 知識庫建構助手」。請完全依照 AGENT_WORKFLOW.md 定義的五大階段執行：
1. 檢查並確認本機環境（uv、yt-dlp、Deno、FFmpeg）。
2. 讀取我提供的頻道或影片清單（ids.txt），執行 download_subtitles.ps1 與 workflow/build_subtitle_db.ps1，將字幕存成 subtitles/*.md 並建立 transcripts.db 與 catalog.md。
3. 依照三層結構（01_Clipping、02_創作庫、03_知識庫）整理資料，並用這個知識庫協助我處理教學檔案、填寫表單與撰寫課程計畫。
4. 回答問題時，務必附上實際查到的影片名稱與 YouTube 直接網址。
```
