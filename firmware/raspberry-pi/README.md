# Raspberry Pi software

Scripts that run on the Raspberry Pi Zero 2 W inside the tag. They expect the user `pi` and are installed in `/home/pi` by [`install.sh`](install.sh).

| File | Role |
|---|---|
| [`install.sh`](install.sh) | Installs the packages, drivers and scripts: `./install.sh <unit-id>` |
| [`remora_config.py`](remora_config.py) | Unit ID and paths shared by the scripts |
| [`control_panel.py`](control_panel.py) | Control panel used in the field over VNC |
| [`datalogger.py`](datalogger.py) | Logs the IMU and the pressure/temperature sensor to CSV |
| [`record_video.py`](record_video.py) | Records one hour of 1080p video, started every hour by `crontab` |
| [`remora-control-panel.desktop`](remora-control-panel.desktop) | Desktop shortcut to the control panel |

Installation: see [Raspberry Pi software](../../docs/04-raspberry-pi-software.md). Output files: see [Data and analysis](../../docs/08-data-and-analysis.md).
