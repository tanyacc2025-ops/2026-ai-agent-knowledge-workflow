# download_and_convert.ps1
# PowerShell script to download a YouTube video with yt-dlp and convert to MP4 if needed.
# Usage:
#   .\download_and_convert.ps1 -url "https://www.youtube.com/watch?v=VIDEO_ID" -outputName "MyVideo"
# This will create "MyVideo.webm" (or other format) and, if the download is a WebM file,
# re‑package it into "MyVideo.mp4" and delete the original WebM.

param(
    [Parameter(Mandatory=$true)]
    [string]$url,
    [string]$outputName = "output"
)

# 1️⃣ Download the best video + best audio (merged into a single file when possible).
#    yt-dlp will choose the best available formats and output a file named "$outputName.<ext>".
#    The "bestvideo+bestaudio/best" selector prefers separate video & audio streams and merges them.
yt-dlp -f "bestvideo+bestaudio/best" -o "${outputName}.%(ext)s" $url

# 2️⃣ If the resulting file is a WebM, re‑wrap it into MP4 without re‑encoding.
if (Test-Path "${outputName}.webm") {
    ffmpeg -i "${outputName}.webm" -c copy "${outputName}.mp4"
    # Optionally keep the original WebM by removing "-k" from the Remove-Item command.
    Remove-Item "${outputName}.webm"
}
