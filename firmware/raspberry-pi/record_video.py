#!/usr/bin/env python3
"""Record one video file of just under an hour with rpicam-vid.

Started every hour by the pi user's crontab (see control_panel.py).
"""
import subprocess
import sys
import time
from pathlib import Path
import signal

from remora_config import UNIT_ID, VIDEO_DIR as VIDEO_DIR_STR

# --- CONFIGURATION ---
DURATION_MIN = 59
DURATION_SEC_EXTRA = 30
DURATION_TOTAL_SEC = (DURATION_MIN * 60) + DURATION_SEC_EXTRA

WIDTH = 1920
HEIGHT = 1080
FRAMERATE = 25
BITRATE = 8000000  # 8Mbps for good 1080p quality

# Paths
VIDEO_DIR = Path(VIDEO_DIR_STR)

# --- SETUP ---
def signal_handler(sig, frame):
    print("\nRecording interrupted by user. Finalizing file...", file=sys.stderr)
    sys.exit(0)

signal.signal(signal.SIGINT, signal_handler)

def main():
    # 1. Ensure directory exists
    try:
        VIDEO_DIR.mkdir(parents=True, exist_ok=True)
        print(f"Output directory ready: {VIDEO_DIR}")
    except PermissionError:
        print(f"Error: Cannot write to {VIDEO_DIR}. Check permissions.", file=sys.stderr)
        sys.exit(1)

    # 2. Generate Filename with LOCAL timestamp (No milliseconds)
    # Uses time.localtime() to respect the Pi's configured timezone
    local_struct = time.localtime()
    timestamp_str = time.strftime("%Y%m%d_%H%M%S", local_struct)
    
    filename = f"OF_{UNIT_ID}_{timestamp_str}.h264"
    output_path = VIDEO_DIR / filename

    # Never overwrite an existing file. The Pi has no real-time clock: after a
    # restart without network, its clock can go back to an earlier time and
    # produce the name of a file that is already on the card.
    n = 1
    while output_path.exists():
        filename = f"OF_{UNIT_ID}_{timestamp_str}_{n}.h264"
        output_path = VIDEO_DIR / filename
        n += 1

    print(f"Starting recording: {filename}")
    print(f"Settings: {WIDTH}x{HEIGHT} @ {FRAMERATE}fps, {DURATION_TOTAL_SEC}s")
    print(f"Local Time: {time.strftime('%Y-%m-%d %H:%M:%S %Z', local_struct)}")

    # 3. Build Command
    cmd = [
        "rpicam-vid",
        "--codec", "h264",
        "--width", str(WIDTH),
        "--height", str(HEIGHT),
        "--framerate", str(FRAMERATE),
        "--bitrate", str(BITRATE),
        "--timeout", str(DURATION_TOTAL_SEC * 1000),
        "--output", str(output_path),
        "--nopreview",
        "--profile", "high",
        "--level", "4.2"
    ]

    # 4. Execute
    try:
        # Check if command exists first
        subprocess.run(["which", "rpicam-vid"], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        
        process = subprocess.run(cmd)
        
        if process.returncode == 0:
            print(f"\nSuccess: Video saved to {output_path}")
        elif process.returncode == 130:
            print(f"\nStopped early. Video saved up to interruption: {output_path}")
        else:
            print(f"\nError: rpicam-vid exited with code {process.returncode}", file=sys.stderr)
            
    except subprocess.CalledProcessError:
        print("Error: 'rpicam-vid' command not found. Is the camera stack installed?", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
