#!/usr/bin/env python3
"""Convert Remora .h264 videos to MP4 with the date and time written on the image.

The start time is read from the file name (OF_<unit>_YYYYMMDD_HHMMSS.h264,
Pi local time), so each frame shows the time it was filmed. This makes it
easy to line up the video with the sensor log. Needs ffmpeg.

Examples:
    python video_with_clock.py OF_remora9_20250613_001000.h264
    python video_with_clock.py Camera/*.h264 --label "Turtle 12"
    python video_with_clock.py clip.h264 --start "2025-06-13 00:10:00"
    python video_with_clock.py *.h264 --encoder h264_videotoolbox   (hardware encoder on a Mac)
"""

import argparse
import calendar
import glob
import platform
import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

NAME_PATTERN = re.compile(r"_(\d{8})_(\d{6})(?:_\d+)?\.h264$", re.IGNORECASE)

DEFAULT_FONTS = {
    "Windows": "C:/Windows/Fonts/arial.ttf",
    "Darwin": "/System/Library/Fonts/Supplemental/Arial.ttf",
    "Linux": "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
}


def parse_args():
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("videos", nargs="+", help=".h264 files written by record_video.py (wildcards allowed)")
    p.add_argument("--start", help="start date and time, 'YYYY-MM-DD HH:MM:SS' (default: read from the file name)")
    p.add_argument("--label", default="", help="text written before the date, for example the turtle's name")
    p.add_argument("--framerate", type=float, default=25, help="frame rate of the recording (default: 25)")
    p.add_argument("--encoder", default="libx264",
                   help="ffmpeg video encoder (default: libx264; h264_videotoolbox on a Mac is faster)")
    p.add_argument("--font", help="TrueType font file for the text (default: Arial or DejaVu Sans)")
    p.add_argument("--size", type=int, default=36, help="text size in pixels (default: 36)")
    p.add_argument("--out-dir", type=Path, help="folder for the MP4 files (default: next to each video)")
    p.add_argument("--overwrite", action="store_true", help="replace MP4 files that already exist")
    return p.parse_args()


def start_time(video, start_arg):
    """Start of the recording, from --start or from the file name."""
    if start_arg:
        return datetime.strptime(start_arg, "%Y-%m-%d %H:%M:%S")
    m = NAME_PATTERN.search(video.name)
    if not m:
        raise ValueError(f"cannot read the start time from '{video.name}': use --start")
    return datetime.strptime(m.group(1) + m.group(2), "%Y%m%d%H%M%S")


def escape(text):
    """Escape a value for an ffmpeg filter option."""
    return text.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")


def drawtext_filter(start, label, font, size):
    # The clock is the frame time (pts) added to the start time. The start
    # time is given as if it were UTC, so that gmtime prints the Pi local time.
    offset = calendar.timegm(start.timetuple())
    clock = f"%{{pts\\:gmtime\\:{offset}\\:%Y-%m-%d %H\\\\\\:%M\\\\\\:%S}}"
    text = (escape(label) + " " if label else "") + clock
    options = [f"text='{text}'", "x=20", "y=20", f"fontsize={size}", "fontcolor=white",
               "box=1", "boxcolor=black@0.4", "boxborderw=6"]
    if font:
        options.insert(0, f"fontfile='{escape(font)}'")
    return "drawtext=" + ":".join(options)


def convert(video, args, font):
    start = start_time(video, args.start)
    out_dir = args.out_dir or video.parent
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / (video.stem + "_clock.mp4")
    if out.exists() and not args.overwrite:
        print(f"Skipped, already exists: {out}")
        return
    quality = ["-crf", "23", "-preset", "veryfast"] if args.encoder == "libx264" else ["-b:v", "8M"]
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-stats", "-y",
           "-framerate", str(args.framerate), "-i", str(video),
           "-vf", drawtext_filter(start, args.label, font, args.size),
           "-c:v", args.encoder, *quality, "-pix_fmt", "yuv420p", str(out)]
    print(f"{video.name}: start {start:%Y-%m-%d %H:%M:%S} -> {out}")
    subprocess.run(cmd, check=True)


def main():
    args = parse_args()
    if not shutil.which("ffmpeg"):
        sys.exit("ffmpeg not found: install it from https://ffmpeg.org and add it to the PATH.")
    font = args.font or DEFAULT_FONTS.get(platform.system())
    if font and not Path(font).exists():
        print(f"Font {font} not found, using ffmpeg's default font.")
        font = None

    videos = [Path(f) for pattern in args.videos for f in (glob.glob(pattern) or [pattern])]
    failed = 0
    for video in videos:
        try:
            convert(video, args, font)
        except (ValueError, OSError, subprocess.CalledProcessError) as e:
            print(f"{video.name}: {e}", file=sys.stderr)
            failed += 1
    if failed:
        sys.exit(f"{failed} of {len(videos)} videos failed.")


if __name__ == "__main__":
    main()
