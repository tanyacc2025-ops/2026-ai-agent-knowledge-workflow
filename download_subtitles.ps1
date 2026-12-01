# download_subtitles.ps1
# PowerShell script to download subtitles (manual first, then auto-generated)
# for a list of YouTube video IDs in ids.txt and save them as Markdown (.md)
# inside the "subtitles" folder.

$idsFile = Join-Path $PSScriptRoot "ids.txt"
$subtitleDir = Join-Path $PSScriptRoot "subtitles"

# Prefer Deno in user profile if installed
$denoBin = Join-Path $env:USERPROFILE ".deno\bin"
if ((Test-Path $denoBin) -and ($env:PATH -notlike "*$denoBin*")) {
    $env:PATH += ";$denoBin"
}

# Prefer yt-dlp from local .venv if available
$venvYtDlp = Join-Path $PSScriptRoot ".venv\Scripts\yt-dlp.exe"
$ytDlpCmd = if (Test-Path $venvYtDlp) { $venvYtDlp } else { "yt-dlp" }

if (-Not (Test-Path $subtitleDir)) {
    New-Item -ItemType Directory -Path $subtitleDir | Out-Null
}

if (-Not (Test-Path $idsFile)) {
    Write-Error "IDs file not found: $idsFile"
    exit 1
}

$languages = @("en", "zh-Hant", "ko", "ja", "zh-CN")

Get-Content $idsFile | ForEach-Object {
    $videoId = $_.Trim()
    if ([string]::IsNullOrWhiteSpace($videoId)) { return }

    $mdPath = Join-Path $subtitleDir "${videoId}.md"
    if (Test-Path $mdPath) {
        Write-Host "Skip existing: $mdPath"
        return
    }

    $url = "https://www.youtube.com/watch?v=$videoId"
    Write-Host "Processing $url"

    $downloadedSrt = $null
    foreach ($lang in $languages) {
        foreach ($modeFlag in @("--write-sub", "--write-auto-sub")) {
            & $ytDlpCmd --skip-download $modeFlag --sub-lang $lang --convert-subs srt -o "${subtitleDir}\${videoId}.%(ext)s" $url | Out-Null
            $downloadedSrt = Get-ChildItem -Path $subtitleDir -Filter "${videoId}*.srt" -ErrorAction SilentlyContinue | Select-Object -First 1
            if ($downloadedSrt) { break }
        }
        if ($downloadedSrt) { break }
    }

    if ($downloadedSrt) {
        $rawSrt = Get-Content -Path $downloadedSrt.FullName -Raw -Encoding UTF8
        $header = @(
            "# YouTube 字幕：$videoId",
            "",
            "- **影片網址**：$url",
            "- **影片 ID**：``$videoId``",
            "- **來源檔案**：``$($downloadedSrt.Name)``",
            "",
            "---",
            "",
            $rawSrt
        ) -join "`n"
        Set-Content -Path $mdPath -Value $header -Encoding UTF8
        Remove-Item -Path $downloadedSrt.FullName -Force
        Write-Host "Saved subtitle as $mdPath"
    } else {
        Write-Warning "No subtitles found for $videoId"
    }
}
