# 6. Field guide

This guide takes you through one deployment, from charging the tag to downloading the data. It assumes the tag has been [built](03-build-the-tag.md) and set up as described in [Raspberry Pi software](04-raspberry-pi-software.md) and [Locator](05-locator-argos-gnss-lora.md).

<!-- nav:toc -->
**On this page**

- [Permits and animal welfare](#permits-and-animal-welfare)
- [What you need](#what-you-need)
- [1. Charge the batteries](#1-charge-the-batteries)
- [2. Phone hotspot and VNC Viewer](#2-phone-hotspot-and-vnc-viewer)
- [3. Switch on](#3-switch-on)
- [4. Get a first GNSS position](#4-get-a-first-gnss-position)
- [5. Connect with VNC](#5-connect-with-vnc)
- [6. Start the recordings](#6-start-the-recordings)
- [7. Check that data is being recorded](#7-check-that-data-is-being-recorded)
- [8. Release the turtle](#8-release-the-turtle)
- [9. Find the tag](#9-find-the-tag)
- [10. After recovery](#10-after-recovery)
- [11. Download the data](#11-download-the-data)
- [12. Disable recording](#12-disable-recording)
- [Troubleshooting](#troubleshooting)
<!-- /nav:toc -->

## Permits and animal welfare

Sea turtles are protected species. Attaching a tag requires the permits of the country where you work, and it should be done by, or with, people trained to handle turtles. Keep handling time short, and check that the tag, with its cradle and float, stays light compared with the turtle: a common guideline is to keep it below 3 to 5 % of the animal's body mass.

## What you need

- the Remora tag, its micro-USB cable and the white locking cord
- the handheld LoRa receiver, its Yagi antenna and a power bank
- a phone that can share a Wi-Fi hotspot
- a laptop with [VNC Viewer](https://www.realvnc.com/en/connect/download/viewer/), [FileZilla](https://filezilla-project.org/) and [VLC](https://www.videolan.org/vlc/)
- access to the [CLS environmental monitoring portal](https://environmental-monitoring.groupcls.com/) with the tag's Argos ID
- the cradle already bonded to the turtle's shell, an elastic band and a galvanic time release

## 1. Charge the batteries

The micro-USB port and the switch are behind the front window. Remove the white locking cord, gently pull the front window out of the tube and plug in the micro-USB cable. The charger lights stay on, even when the batteries are full. The same port also charges the LiPo battery of the locator, through the Feather board, but only while the switch is off (down): leave the tag switched off while it charges.

| | |
|---|---|
| ![Opening the front window](images/field-guide/charging-1.jpg) | ![Charging](images/field-guide/charging-2.jpg) |

Charge overnight. Check the next morning that the batteries have charged: a faulty USB cable once left a tag empty after a whole night.


## 2. Phone hotspot and VNC Viewer

Install VNC Viewer on your phone and your laptop. It lets you control the Raspberry Pi inside the tag.

Turn on the hotspot on your phone with the network name and password set on the Raspberry Pi (see [Raspberry Pi software](04-raspberry-pi-software.md#1-operating-system)). Allow the 2.4 GHz band: the Pi Zero 2 W does not support 5 GHz. Keep mobile data on: the Pi sets its clock from the internet when it starts. The Pi connects to this network by itself.

## 3. Switch on

Flip the front switch: up is on, down is off. Lights start blinking on the boards. Check that the green light of the Raspberry Pi blinks.

![Power switch](images/field-guide/power-switch.jpg)

## 4. Get a first GNSS position

While the Raspberry Pi starts, let the tag send its position at least once. Put it outside with a clear view of the sky (no roof or trees), antennas pointing up.

Power the handheld receiver from the power bank and wait for the first coordinates. The receiver also shows the tag's locator battery voltage: check it.

## 5. Connect with VNC

On your phone, open the list of devices connected to the hotspot. Find the one named after the tag (the host name set at installation, for example `remora9`; `raspberrypi` if it was not changed) and note its IP address. Type this address in VNC Viewer and log in with the Pi's user name and password.

Your laptop, your phone and the Raspberry Pi must all be on the phone's hotspot.

## 6. Start the recordings

On the Raspberry Pi desktop, double-click the camera icon (**Remora Control Panel**) and choose *Execute*. The title bar shows the unit ID of the tag.

![Control panel](images/field-guide/control-panel.png)

1. **Photo on desktop** saves a JPG on the desktop. Use it to check the camera angle relative to the shell and the turtle's head.
2. **Start sensors recording** starts logging depth, temperature and motion. The logger also starts again by itself if the Pi reboots.
3. **Start video recording next min** starts the first video at the next full minute. If you click at 7:42:30, the first video starts at 7:43. Each video lasts just under an hour. The next starts at 8:43, then 9:43, and so on until the battery is empty.

The hourly start is handled by `crontab`. To check it, type `crontab -e` in a terminal (or `crontab -l` to only display it). If the line is uncommented (white), a recording will start every hour at the minute shown. If it starts with `#` (green), video is disabled. The `@reboot` line restarts the sensor logger after a reboot.

![Crontab](images/field-guide/crontab.png)

To stop a recording in progress, click **Disable recording**, then **Reboot Raspberry Pi**. A reboot alone is not enough: the scheduled recordings start again after it.

## 7. Check that data is being recorded

Always check before release.

- **Sensors**: in `/home/pi/Desktop/Data/Datalog`, a file named like `datalog_remora9_26_11_03_07_42.csv` must grow every few seconds.
- **Camera**: in `/home/pi/Desktop/Data/Camera`, the newest file, named like `OF_remora9_20261103_074300.h264`, must grow.

Here `remora9` is the unit ID of the tag.

![Datalog folder](images/field-guide/datalog-folder.png)

## 8. Release the turtle

Once the GNSS position has reached the LoRa receiver and both recordings are running, close the tag: check that the O-rings of the front flange are clean and greased, push the front window fully home and put the locking cord back in place.

Then attach the tag to the cradle on the turtle's shell with the elastic band and the galvanic time release.

Go through the [deployment checklist](07-deployment-checklist.md) before you let the turtle go. Print one copy per deployment.

![Attaching a tag at night under red light](photos/mission-05.jpg)


## 9. Find the tag

About 12 hours after release (less in warm water), the galvanic release should have dissolved and the tag should be floating.

GNSS and Argos only work when the antennas are out of the water. In wind and waves, the tag may send no position until the sea calms down: once, the team searched for 9 hours before the tag sent a position at dusk.

- **Argos**: log in to the CLS portal and check whether positions have come in. Processing Argos data can take several hours.
- **LoRa**: within range, the handheld receiver shows the tag's GNSS position. Point the Yagi antenna towards the tag: the signal strength and the beeps help you get closer.

Use both sources to go out by boat and pick up the tag.

![Handheld receiver showing a position](photos/lora-receiver.jpg)

## 10. After recovery

1. Rinse the tag in fresh water to remove the salt, then let it dry.
2. Remove the locking cord from the front, pull the front window and switch off.
3. Plug in the charging cable and wait a few minutes for the battery voltage to come up.

## 11. Download the data

You can download the data over Wi-Fi or with a USB cable. Either way, the tag keeps charging while the cable is plugged in.

When the tag is switched on again, the recordings are still scheduled: the logger starts again after 30 s and the video at the next scheduled minute. As soon as you can reach the Pi, click **Disable recording** in the control panel (see [step 12](#12-disable-recording)), then download the data.

12 hours of video take about 43 GB. Over Wi-Fi, at about 2 MB/s, this takes around 6 hours: the USB cable is usually faster.

**Over Wi-Fi**

1. Connect your laptop to the phone's hotspot.
2. Switch the tag on and plug the USB cable into a charger.
3. In FileZilla, connect to `sftp://<pi-ip>` with the Pi's user name and password, then click *Quickconnect*.
4. Download `Desktop/Data/Datalog` and `Desktop/Data/Camera` to your laptop.

**With a USB cable**

The front micro-USB port is also connected to the Raspberry Pi's data lines. The Pi then acts as a network adapter for the computer (USB gadget mode, set up by `install.sh`).

1. Plug the tag into your laptop with a micro-USB data cable (not a charge-only cable), then switch it on.
2. Wait about a minute: a new network connection appears on the laptop and gets an address automatically.
3. In FileZilla, connect to `sftp://10.42.0.1` with the Pi's user name and password.
4. Download `Desktop/Data/Datalog` and `Desktop/Data/Camera`.

On Windows, if no network connection appears, the "USB Ethernet/RNDIS Gadget" driver may have to be selected by hand in the Device Manager. See [Data and analysis](08-data-and-analysis.md) to read the files.

## 12. Disable recording

When the Raspberry Pi starts again, the hourly video and the sensor logger are still scheduled. Click **Disable recording** in the control panel to avoid filling the card, and check with `crontab -l` that both lines are commented out. Then reboot to stop the recordings that are already running.

## Troubleshooting

| Problem | What to do |
|---|---|
| No JPG on the desktop after *Photo on desktop* | Reboot the Raspberry Pi and try again. |
| The Raspberry Pi is very slow | A video may be recording. Click *Disable recording*, reboot and try again. |
| VNC cannot reach the Raspberry Pi | Check the hotspot settings and the list of connected devices. Make sure the laptop is on the same hotspot. |
| Still no access, network settings correct | The SD card may be full. Connect with `ssh pi@<pi-ip>`, delete large files, reboot and try again. |
| No positions on the CLS portal | Argos data can take hours to be processed. Check with the handheld LoRa receiver if you can. |
| No GNSS position during tests on land | Test outside, away from buildings and metal structures, antennas pointing up. Check that the copper tape shield of the GNSS antenna is in place. |
| The video is blurred | The camera mount may have come loose. Open the tag and glue it back with epoxy. |
| The SD card is full but holds little data | Check the size of the system logs with `sudo du -sh /var/log`. Large `syslog` or `kern.log` files can be deleted with `sudo rm`. |
| The batteries do not charge | Try another USB cable and charger. |

<!-- nav:footer -->
---

[← 5. Locator: Argos, GNSS and LoRa](05-locator-argos-gnss-lora.md) · [Documentation index](README.md) · [7. Deployment checklist →](07-deployment-checklist.md)
