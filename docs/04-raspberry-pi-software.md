# 4. Raspberry Pi software

This guide prepares the Raspberry Pi Zero 2 W that records video and sensor data. An installation script does most of the work.

<!-- nav:toc -->
**On this page**

- [1. Operating system](#1-operating-system)
- [2. Install the Remora software](#2-install-the-remora-software)
- [3. Test](#3-test)
- [How the scripts work](#how-the-scripts-work)
<!-- /nav:toc -->

## 1. Operating system

1. Flash **Raspberry Pi OS with desktop (64-bit)** on the microSD card with [Raspberry Pi Imager](https://www.raspberrypi.com/software/). The desktop is needed for the control panel used over VNC. The scripts use the `rpicam-*` camera tools, available since the Bookworm release.
2. In the Imager settings:
   - host name: the unit ID of the tag, for example `remora9`. This is the name you will look for in the phone hotspot's list of connected devices.
   - user name `pi`: the scripts expect `/home/pi`. Choose a password.
   - time zone: the one of the deployment site. The file names use the Pi's local time.
   - Wi-Fi network: the SSID and password of the phone hotspot you will use in the field (see the [field guide](06-field-guide.md#2-phone-hotspot-and-vnc-viewer)).
   - enable SSH.
3. Put the card in the Pi, power it and wait until it shows up on the network.

## 2. Install the Remora software

Connect to the Pi with `ssh pi@<pi-ip>`, then:

```bash
git clone https://github.com/Fondation-Octopus/Remora.git
cd Remora/firmware/raspberry-pi
./install.sh remora9
```

Replace `remora9` with the name of your tag. It appears in the control panel title and in the names of the data files.

The script:

- installs the system packages (`python3-tk`, `python3-smbus`, `i2c-tools`, `rpicam-apps`, `git`);
- installs the sensor drivers for the `pi` user: [`icm20948`](https://github.com/pimoroni/icm20948-python) (Pimoroni) and [`ms5837`](https://github.com/bluerobotics/ms5837-python) (Blue Robotics);
- enables I2C and VNC;
- sets up USB gadget mode, so that the data can be downloaded through the front USB port (see the [field guide](06-field-guide.md#11-download-the-data));
- limits the size of the system logs;
- copies the scripts to `/home/pi`, writes the unit ID in `remora_config.py` and puts the **Remora Control Panel** icon on the desktop;
- creates the `Desktop/Data/Camera` and `Desktop/Data/Datalog` folders.

You can run it again after an update: it replaces the scripts and keeps the data. Then reboot:

```bash
sudo reboot
```

## 3. Test

Check that both sensors answer on the I2C bus:

```bash
i2cdetect -y 1
```

The Bar30 shows up at `0x76` and the ICM20948 at `0x68` (or `0x69` if its address jumper was changed; the logger tries both).

Then, over VNC:

1. Open the control panel and click **Photo on desktop**: a JPG appears on the desktop.
2. Click **Start sensors recording**: a CSV file grows in `Desktop/Data/Datalog`. If a sensor does not answer, the logger stops at once and the control panel shows an error after a few seconds.
3. Click **Start video recording next min**: a `.h264` file appears in `Desktop/Data/Camera` at the start of the next minute.
4. Click **Disable recording**, then **Reboot Raspberry Pi**.

## How the scripts work

| Script | Role |
|---|---|
| [`control_panel.py`](../firmware/raspberry-pi/control_panel.py) | Tkinter window with five buttons. Takes a test photo, starts the logger, schedules or disables the recordings through `crontab`, reboots the Pi. |
| [`datalogger.py`](../firmware/raspberry-pi/datalogger.py) | Reads the Bar30 and the ICM20948, writes one CSV row, waits 0.1 s and starts again: about 5.5 rows per second. Only one copy runs at a time. |
| [`record_video.py`](../firmware/raspberry-pi/record_video.py) | Records one 59 min 30 s H.264 file with `rpicam-vid` (1920x1080, 25 fps, 8 Mbit/s). |
| [`remora_config.py`](../firmware/raspberry-pi/remora_config.py) | Unit ID and paths shared by the scripts. |
| [`remora-control-panel.desktop`](../firmware/raspberry-pi/remora-control-panel.desktop) | Desktop shortcut to the control panel. |
| [`install.sh`](../firmware/raspberry-pi/install.sh) | Installation script. |

**Video scheduling.** *Start video recording next min* adds this line to the `pi` user's crontab, where `M` is the next minute:

```
M * * * * python3 /home/pi/record_video.py
```

The video script then runs every hour at minute `M` and records for 59 min 30 s, so the files follow each other with a 30 s gap, until the batteries are empty.

**Sensor logging.** *Start sensors recording* starts the logger at once and adds this line, so that logging starts again 30 s after a reboot or a power cut:

```
@reboot sleep 30 && python3 /home/pi/datalogger.py
```

**Disable recording** comments out both lines (`# ...`). Recordings already running go on until the next reboot. As long as the lines are not commented out, recording **starts again after every reboot**: the logger 30 s after start-up, the video only at minute `M` of the next hour. After a power cut, up to one hour of video can therefore be missing.

**Stopping a recording.** Click **Disable recording** first, then **Reboot Raspberry Pi**. A reboot alone does not stop anything: the scheduled lines start the recordings again.

**Clock.** The Pi has no real-time clock. It sets its time from the internet through the phone hotspot when it starts, and the file names and timestamps use this time. Make sure the phone has mobile data when you switch the tag on.

<!-- nav:footer -->
---

[← 3. Build the tag](03-build-the-tag.md) · [Documentation index](README.md) · [5. Locator: Argos, GNSS and LoRa →](05-locator-argos-gnss-lora.md)
