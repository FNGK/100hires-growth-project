#!/usr/bin/env python3
"""
Fetch public YouTube captions and write a markdown file under research/youtube-transcripts/.

Uses youtube-transcript-api (no API key). Only works when captions exist.

Example:
  python scripts/fetch_youtube_transcript.py dQw4w9WgXcQ --slug rick-astley --channel-slug never-gonna
"""

from __future__ import annotations

import argparse
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

try:
    from youtube_transcript_api import YouTubeTranscriptApi
    from youtube_transcript_api._errors import NoTranscriptFound, TranscriptsDisabled, VideoUnavailable
except ImportError:
    print("Install dependencies: pip install -r requirements.txt", file=sys.stderr)
    raise


def slugify(text: str, max_len: int = 60) -> str:
    s = text.lower().strip()
    s = re.sub(r"[^\w\s-]", "", s)
    s = re.sub(r"[-\s]+", "-", s).strip("-")
    return s[:max_len] or "video"


def fetch_lines(video_id: str) -> tuple[list[str], str | None]:
    """Return transcript lines and detected language code (if any)."""
    ytt_api = YouTubeTranscriptApi()
    transcript = ytt_api.fetch(video_id)
    lang = getattr(transcript, "language_code", None)
    lines: list[str] = []
    for snip in transcript:
        start = getattr(snip, "start", None)
        text = (getattr(snip, "text", "") or "").replace("\n", " ").strip()
        if start is not None:
            lines.append(f"[{start:.1f}s] {text}")
        else:
            lines.append(text)
    return lines, lang


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    default_out_root = root / "research" / "youtube-transcripts"

    p = argparse.ArgumentParser(description="Download YouTube captions to a markdown file.")
    p.add_argument("video_id", help="YouTube video ID (11 chars from URL)")
    p.add_argument(
        "--channel-slug",
        required=True,
        help="Subfolder under research/youtube-transcripts/ (e.g. ahrefs, holistic-seo)",
    )
    p.add_argument(
        "--slug",
        help="Short filename slug; default derived from first caption line",
    )
    p.add_argument(
        "--title",
        default="",
        help="Human title for the markdown header",
    )
    p.add_argument(
        "--url",
        default="",
        help="Canonical watch URL",
    )
    p.add_argument(
        "--published",
        default="",
        help="ISO or human publish date if known (optional)",
    )
    p.add_argument(
        "--out-root",
        type=Path,
        default=default_out_root,
        help="Override output root directory",
    )
    args = p.parse_args()
    video_id = args.video_id.strip()
    if len(video_id) != 11:
        print("Warning: typical YouTube IDs are 11 characters.", file=sys.stderr)

    try:
        lines, lang = fetch_lines(video_id)
    except (TranscriptsDisabled, VideoUnavailable, NoTranscriptFound) as e:
        print(f"Could not fetch transcript: {e}", file=sys.stderr)
        return 2

    title = args.title or f"YouTube video {video_id}"
    slug = args.slug or slugify(lines[0] if lines else video_id)
    date_prefix = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    out_dir = args.out_root / args.channel_slug
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{date_prefix}__{slug}.md"

    url = args.url or f"https://www.youtube.com/watch?v={video_id}"
    generated = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ")

    parts = [
        f"# {title}",
        "",
        "- **Video URL:** " + url,
        "- **Video ID:** `" + video_id + "`",
        "- **Transcript source:** `youtube-transcript-api` (public captions)",
        "- **Caption language:** " + (lang or "unknown"),
        "- **Published (if provided):** " + (args.published or "not specified"),
        "- **File generated (UTC):** " + generated,
        "",
        "## Transcript",
        "",
        "\n".join(lines),
        "",
    ]
    out_path.write_text("\n".join(parts), encoding="utf-8")
    print(f"Wrote {out_path.relative_to(root)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
