"""Index subtitle Markdown files into SQLite (transcripts.db) and catalog.md."""

import glob
import os
import sqlite3
import subprocess

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUBDIR = os.path.join(BASE, "subtitles")
DB_PATH = os.path.join(BASE, "transcripts.db")
CATALOG_PATH = os.path.join(BASE, "catalog.md")


def fetch_title(video_id: str) -> str:
    """Resolve YouTube video title via yt-dlp, falling back to placeholder."""
    venv_ytdlp = os.path.join(BASE, ".venv", "Scripts", "yt-dlp.exe")
    cmd = venv_ytdlp if os.path.exists(venv_ytdlp) else "yt-dlp"
    try:
        result = subprocess.run(
            [cmd, "--get-title", f"https://www.youtube.com/watch?v={video_id}"],
            capture_output=True,
            text=True,
            check=True,
            timeout=20,
        )
        return result.stdout.strip() or "(unknown title)"
    except Exception:
        return "(unknown title)"


def main() -> None:
    os.makedirs(SUBDIR, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute(
        """
        CREATE TABLE IF NOT EXISTS transcripts (
            video_id TEXT PRIMARY KEY,
            title TEXT,
            content TEXT
        )
        """
    )

    catalog_lines = ["# 教學影片字幕目錄", ""]

    for md_path in sorted(glob.glob(os.path.join(SUBDIR, "*.md"))):
        video_id = os.path.splitext(os.path.basename(md_path))[0]
        with open(md_path, "r", encoding="utf-8") as f:
            content = f.read().strip()

        title = fetch_title(video_id)
        c.execute(
            "INSERT OR REPLACE INTO transcripts (video_id, title, content) VALUES (?, ?, ?)",
            (video_id, title, content),
        )
        catalog_lines.append(
            f"- [{video_id}](subtitles/{video_id}.md) — {title} ([YouTube](https://www.youtube.com/watch?v={video_id}))"
        )

    conn.commit()
    conn.close()

    with open(CATALOG_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(catalog_lines) + "\n")


if __name__ == "__main__":
    main()
