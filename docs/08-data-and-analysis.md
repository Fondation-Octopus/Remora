# 8. Data and analysis

All data is stored on the Raspberry Pi's microSD card, under `/home/pi/Desktop/Data/`.

## Sensor log

**Location**: `Data/Datalog/datalog_<unit-id>_YY_MM_DD_HH_MM.csv`, one file each time the logger starts (date and time of the start, Pi local time). `<unit-id>` is the name given to the tag at installation, for example `remora9`.

**Rate**: one reading, then a 0.1 s pause. Reading the sensors takes about 80 ms, so you get about 5.5 rows per second (one row every 0.18 s).

| Column | Content | Unit |
|---|---|---|
| `Timestamp` | Unix time from the Pi clock | s |
| `Accel_X`, `Accel_Y`, `Accel_Z` | Acceleration (ICM20948) | g |
| `Gyro_X`, `Gyro_Y`, `Gyro_Z` | Angular rate (ICM20948) | deg/s |
| `Mag_X`, `Mag_Y`, `Mag_Z` | Magnetic field (ICM20948) | µT |
| `Pressure` | Absolute pressure (Bar30) | mbar |
| `Temperature` | Water temperature (Bar30) | °C |

In the logs, the IMU values come in steps of 1/2048 g for the accelerometer, 1/131 deg/s for the gyroscope (±250 deg/s range) and 0.15 µT for the magnetometer. The magnetometer is not calibrated: correct the hard-iron offset before computing a heading.

**Example**: [`examples/datalog-sample.csv`](examples/datalog-sample.csv) holds 5 minutes of a log recorded out of the water in June 2023 (1658 rows).

```
Timestamp,Accel_X,Accel_Y,Accel_Z,Gyro_X,Gyro_Y,Gyro_Z,Mag_X,Mag_Y,Mag_Z,Pressure,Temperature
1686586785.9800308,-1.00244140625,-0.11474609375,-0.05126953125,0.9236641221374046,0.05343511450381679,0.1297709923664122,-33.15,20.55,65.39999999999999,996.6585574787198,22.08015750122955
```

A cell is empty when a sensor could not be read.

**Depth**: depth in metres ≈ (`Pressure` − surface pressure) / 100.5 in sea water. Take the surface pressure from the rows logged before release.

**Time**: the Pi has no real-time clock. It sets its time from the internet through the phone hotspot when it starts, so keep mobile data on when you switch the tag on.

## Video

**Location**: `Data/Camera/OF_<unit-id>_YYYYMMDD_HHMMSS.h264`, one file per hour (start date and time, Pi local time).

| Setting | Value |
|---|---|
| Resolution | 1920 x 1080 |
| Frame rate | 25 fps |
| Codec | H.264 High profile, level 4.2, raw stream without a container |
| Bit rate | 8 Mbit/s, about 3.6 GB per hour |
| Length | 59 min 30 s per file, with a 30 s gap between files |

A 64 GB card holds about 15 hours of video once the operating system is installed.

The `.h264` files play in [VLC](https://www.videolan.org/vlc/). To put them in an MP4 container without re-encoding:

```bash
ffmpeg -framerate 25 -i OF_remora9_20261103_074300.h264 -c copy OF_remora9_20261103_074300.mp4
```

To line up video and sensor data, use the start time in the video file name and the `Timestamp` column. The file names use the Pi's local time, while `Timestamp` is Unix time (UTC): convert one to the other with the time zone set on the Pi. The analysis tools below take care of it (`--tz` option of `plot_dive_profile.py`).

## Analysis tools

The [`tools/`](../tools/README.md) folder has two scripts for your computer:

- [`plot_dive_profile.py`](../tools/plot_dive_profile.py) plots depth and temperature over time from a sensor log;
- [`video_with_clock.py`](../tools/video_with_clock.py) converts the videos to MP4 with the date and time written on each frame.

<!-- nav:footer -->
---

[← 7. Deployment checklist](07-deployment-checklist.md) · [Documentation index](README.md) · [9. Project history →](09-project-history.md)
