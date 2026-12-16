# Data analysis tools

Scripts to run on your computer after downloading the data from a tag (see [Data and analysis](../docs/08-data-and-analysis.md)). They need Python 3.9 or later.

```bash
pip install -r requirements.txt
```

## Dive profile

[`plot_dive_profile.py`](plot_dive_profile.py) turns a sensor log into a plot of depth and water temperature over time (PDF or PNG).

```bash
python plot_dive_profile.py datalog_remora9_25_06_12_23_41.csv --tz Europe/Athens --title "Turtle 12"
```

| Option | Use |
|---|---|
| `--out dive.png` | Output file, `.pdf` or `.png` (default: next to the log, as PDF) |
| `--tz Europe/Athens` | Time zone of the time axis (default: UTC) |
| `--start`, `--end` | Keep only part of the log, for example `--start "2025-06-13 00:10"` to drop the time before release |
| `--surface-pressure 1013` | Surface pressure in mbar (default: the lowest pressure in the log) |
| `--mbar-per-metre 98.1` | For fresh water (default: 100.5, sea water) |
| `--csv-out log_depth.csv` | Also save the log with a readable date and time and the depth on each row |

Gaps in the log (tag switched off) are left blank on the plot.

Example with the [sample log](../docs/examples/datalog-sample.csv):

```bash
python plot_dive_profile.py ../docs/examples/datalog-sample.csv --out sample.png
```

## Video with a clock

[`video_with_clock.py`](video_with_clock.py) converts the `.h264` files to MP4 and writes the date and time on each frame, so you can match what you see with the sensor log. It needs [ffmpeg](https://ffmpeg.org/) on the PATH.

```bash
python video_with_clock.py Camera/*.h264 --label "Turtle 12"
```

The start time comes from the file name (`OF_<unit>_YYYYMMDD_HHMMSS.h264`, Pi local time). If a file was renamed, give it with `--start "2025-06-13 00:10:00"`.

| Option | Use |
|---|---|
| `--label "Turtle 12"` | Text written before the date |
| `--out-dir mp4/` | Folder for the MP4 files (default: next to each video) |
| `--encoder h264_videotoolbox` | Hardware encoder, much faster on a Mac (default: `libx264`) |
| `--framerate 25` | Frame rate of the recording (default: 25, as set in `record_video.py`) |
| `--font`, `--size` | Font file and text size |
| `--overwrite` | Replace MP4 files that already exist |

Converting one hour of 1080p video takes several minutes.
