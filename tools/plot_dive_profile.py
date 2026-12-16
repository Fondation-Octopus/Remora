#!/usr/bin/env python3
"""Plot the dive profile and water temperature from a Remora sensor log.

Reads a datalog_*.csv file written by datalogger.py, converts the pressure to
depth and saves a plot (PDF or PNG). It can also save a copy of the log with a
readable date and time and the depth on each row.

Examples:
    python plot_dive_profile.py datalog_remora9_25_06_12_23_41.csv
    python plot_dive_profile.py datalog.csv --tz Europe/Athens --title "Turtle 12" --out dive.png
    python plot_dive_profile.py datalog.csv --start "2025-06-13 00:10" --csv-out datalog_depth.csv
"""

import argparse
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

import matplotlib

matplotlib.use("Agg")  # no window needed: the plot goes to a file
import matplotlib.dates as mdates  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

# Pressure increase per metre of sea water, in mbar (about 100.5 mbar/m)
MBAR_PER_METRE_SEAWATER = 100.5


def parse_args():
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("csv", type=Path, help="sensor log written by datalogger.py")
    p.add_argument("--out", type=Path,
                   help="output plot, .pdf or .png (default: <csv name>_dive_profile.pdf)")
    p.add_argument("--tz", default="UTC",
                   help="time zone for the time axis, for example Europe/Athens (default: UTC)")
    p.add_argument("--title", help="plot title (default: the file name)")
    p.add_argument("--start", help="ignore rows before this local date and time, for example '2025-06-13 00:10'")
    p.add_argument("--end", help="ignore rows after this local date and time")
    p.add_argument("--surface-pressure", type=float,
                   help="surface pressure in mbar (default: the lowest pressure in the selected rows)")
    p.add_argument("--mbar-per-metre", type=float, default=MBAR_PER_METRE_SEAWATER,
                   help=f"mbar per metre of water (default: {MBAR_PER_METRE_SEAWATER}, sea water; use 98.1 for fresh water)")
    p.add_argument("--csv-out", type=Path,
                   help="also save the log with a 'datetime' and a 'depth_m' column")
    return p.parse_args()


def load_log(path, tz):
    """Read the log, drop unreadable rows and add a time-zone aware datetime column."""
    df = pd.read_csv(path)
    for col in ("Timestamp", "Pressure", "Temperature"):
        if col not in df.columns:
            raise SystemExit(f"{path}: column '{col}' not found. Is this a Remora sensor log?")
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=["Timestamp", "Pressure", "Temperature"])
    if df.empty:
        raise SystemExit(f"{path}: no row with time, pressure and temperature.")
    df["datetime"] = pd.to_datetime(df["Timestamp"], unit="s", utc=True).dt.tz_convert(tz)
    return df.sort_values("datetime").reset_index(drop=True)


def select_period(df, start, end, tz):
    """Keep the rows between start and end, given in local time."""
    if start:
        df = df[df["datetime"] >= pd.Timestamp(start, tz=tz)]
    if end:
        df = df[df["datetime"] <= pd.Timestamp(end, tz=tz)]
    if df.empty:
        raise SystemExit("No data between --start and --end.")
    return df


def break_gaps(df, max_gap_s=60):
    """Insert empty rows where logging stopped, so the plot does not join the gaps."""
    gaps = df["datetime"].diff() > pd.Timedelta(seconds=max_gap_s)
    if not gaps.any():
        return df
    blanks = pd.DataFrame({"datetime": df.loc[gaps, "datetime"] - pd.Timedelta(milliseconds=1)})
    return pd.concat([df, blanks]).sort_values("datetime", kind="stable")


def plot(df, tz, title, out):
    df = break_gaps(df)
    fig, ax_depth = plt.subplots(figsize=(12, 6))
    ax_depth.plot(df["datetime"], df["depth_m"], color="tab:blue", linewidth=1.5, label="Depth")
    ax_depth.set_ylabel("Depth (m)", color="tab:blue")
    ax_depth.tick_params(axis="y", labelcolor="tab:blue")
    ax_depth.invert_yaxis()  # deeper is lower
    ax_depth.grid(True, linestyle="--", alpha=0.5)

    ax_temp = ax_depth.twinx()
    ax_temp.plot(df["datetime"], df["Temperature"], color="tab:red", linewidth=1, label="Temperature")
    ax_temp.set_ylabel("Temperature (°C)", color="tab:red")
    ax_temp.tick_params(axis="y", labelcolor="tab:red")

    locator = mdates.AutoDateLocator(tz=tz)
    ax_depth.xaxis.set_major_locator(locator)
    ax_depth.xaxis.set_major_formatter(mdates.ConciseDateFormatter(locator, tz=tz))
    ax_depth.set_xlabel(f"Time ({tz.key})")

    ax_depth.set_title(title, fontweight="bold")
    fig.tight_layout()
    fig.savefig(out)
    plt.close(fig)


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")  # for the degree sign on Windows consoles
    args = parse_args()
    tz = ZoneInfo(args.tz)
    df = select_period(load_log(args.csv, tz), args.start, args.end, tz)

    surface = args.surface_pressure if args.surface_pressure is not None else df["Pressure"].min()
    df = df.assign(depth_m=(df["Pressure"] - surface) / args.mbar_per_metre)

    out = args.out or args.csv.with_name(args.csv.stem + "_dive_profile.pdf")
    plot(df, tz, args.title or args.csv.name, out)

    minutes = (df["datetime"].iloc[-1] - df["datetime"].iloc[0]).total_seconds() / 60
    span = f"{minutes / 60:.1f} h" if minutes >= 60 else f"{minutes:.0f} min"
    print(f"{len(df)} rows over {span}, surface pressure {surface:.1f} mbar")
    print(f"Maximum depth {df['depth_m'].max():.1f} m, "
          f"temperature {df['Temperature'].min():.1f} to {df['Temperature'].max():.1f} °C")
    print(f"Plot saved: {out}")

    if args.csv_out:
        export = df.assign(datetime=df["datetime"].dt.strftime("%Y-%m-%d %H:%M:%S.%f %Z"))
        export.to_csv(args.csv_out, index=False)
        print(f"Log with date and depth saved: {args.csv_out}")


if __name__ == "__main__":
    main()
