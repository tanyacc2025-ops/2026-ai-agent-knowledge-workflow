# build_subtitle_db.ps1
# 一鍵執行：1. 下載字幕 -> 2. 補齊無字幕佔位檔 -> 3. 建立 SQLite 資料庫與 catalog.md

$repoRoot = Split-Path -Parent $PSScriptRoot
$idsFile = Join-Path $repoRoot "ids.txt"
$subtitleDir = Join-Path $repoRoot "subtitles"
$downloadScript = Join-Path $repoRoot "download_subtitles.ps1"
$indexScript = Join-Path $repoRoot "scripts\index_transcripts.py"

$venvPython = Join-Path $repoRoot ".venv\Scripts\python.exe"
$pythonCmd = if (Test-Path $venvPython) { $venvPython } else { "python" }

# 1. 下載字幕
powershell -ExecutionPolicy Bypass -File $downloadScript

# 2. 補佔位（避免後續建庫漏掉無字幕影片）
if (Test-Path $idsFile) {
    Get-Content $idsFile | ForEach-Object {
        $id = $_.Trim()
        if ([string]::IsNullOrWhiteSpace($id)) { return }
        $md = Join-Path $subtitleDir "${id}.md"
        if (-Not (Test-Path $md)) {
            $placeholder = @(
                "# YouTube 字幕：$id",
                "",
                "- **影片網址**：https://www.youtube.com/watch?v=$id",
                "- **狀態**：No subtitle available（請改用 NotebookLM 或 Whisper 轉錄）"
            ) -join "`n"
            Set-Content -Path $md -Value $placeholder -Encoding UTF8
        }
    }
}

# 3. 建索引（SQLite + catalog.md）
& $pythonCmd $indexScript
