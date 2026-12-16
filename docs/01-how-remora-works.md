# 1. How Remora works

Remora V2 is a 50 mm acrylic tube that holds a camera, motion and depth sensors, and a locator. It is attached to a turtle's shell on a plywood cradle, records video and sensor data, then releases itself, floats to the surface and sends its position so that it can be picked up. This page lists the parts and explains how they are powered and connected.

<!-- nav:toc -->
**On this page**

- [Mechanical parts](#mechanical-parts)
- [Electronic parts](#electronic-parts)
- [Power](#power)
- [Data links](#data-links)
- [Wiring](#wiring)
- [Deployment sequence](#deployment-sequence)
<!-- /nav:toc -->

## Mechanical parts

The numbers match the [exploded view](../hardware/drawings/exploded-view.pdf).

![Exploded view](images/exploded-view.png)

| # | Part | Made from |
|---:|---|---|
| 1 | Window guard | 3D-printed PETG, [`window-guard.stl`](../hardware/3d-models/tag/window-guard.stl) |
| 2 | Front window | Blue Robotics clear acrylic end cap |
| 3 | Front flange | Blue Robotics aluminium O-ring flange |
| 4 | Tube | Blue Robotics 50 mm acrylic tube, 150 mm |
| 5 | Elastic band | Rubber band holding the tag on the cradle |
| 6 | Float, part 1 | 3D-printed TPU, [`float-part-1.stl`](../hardware/3d-models/tag/float-part-1.stl) |
| 7 | Float, part 2 | 3D-printed TPU, [`float-part-2.stl`](../hardware/3d-models/tag/float-part-2.stl) |
| 8 | Rear end cap | 3D-printed resin (SLA), [`rear-end-cap.stl`](../hardware/3d-models/tag/rear-end-cap.stl) |
| 9 | Shell cradle | 3 mm laser-cut plywood, bonded to the shell with epoxy ([cutting plan](../hardware/drawings/shell-cradle-plywood-3mm.pdf)) |
| 10 | Galvanic time release | Neptune Marine Products |
| 11 to 13 | Electronics chassis, parts 1 to 3 | 3D-printed PETG, `electronics-chassis-part-*.stl` |
| – | GNSS antenna extension | 3D-printed PETG, [`gps-antenna-extension.stl`](../hardware/3d-models/tag/gps-antenna-extension.stl). Holds the GNSS antenna above the rear end cap; bonded and sealed with epoxy. |

## Electronic parts

| # | Part | Role |
|---:|---|---|
| 14 | Raspberry Pi Camera Module 3 Wide | Video |
| 15 | DPDT switch | Turns both electrical systems on and off |
| 16 | 2 x 18650 Li-ion cells (Sony VTC6) | Power for the data logger |
| 17 | Raspberry Pi Zero 2 W | Data logger: video, sensors, Wi-Fi access |
| 18 | Adafruit Feather M0 RFM96 (LoRa 433 MHz band) | LoRa beacon |
| 19 | GNSS antenna | GNSS for the Linkit board |
| 20 | LoRa antenna (433 MHz) | The shorter of the two antennas |
| 21 | Argos antenna (401 MHz) | The longer of the two antennas |
| 22 | Blue Robotics Bar30 | Depth and water temperature |
| 23 | ICM20948 9-DoF IMU | Acceleration, rotation, magnetic field |
| 24 | SparkFun LiPo Charger/Booster | Charges the 18650 cells and supplies 5 V to the Pi |
| 25 | Li-ion protection circuit (S-8261) | Protects the two 18650 cells (one circuit for the pack) |
| 26 | Linkit board (Argos + GNSS) | Satellite positioning |
| 27 | LiPo battery 1000 mAh | Power for the Linkit and Feather |
| 28 | Micro-USB breakout | Charging and data port, at the front of the chassis behind the front window |

## Power

- The **data logger** runs on the two 18650 cells, in parallel, through the S-8261 protection circuit and the SparkFun charger/booster, which supplies 5 V to the Raspberry Pi. The cells are charged through the front micro-USB port, whose data lines also go to the Raspberry Pi (data download in USB gadget mode).
- The **locator** (Linkit and Feather) runs on the 1000 mAh LiPo battery, plugged in with a JST BEC connector. This battery has its own built-in protection circuit. The Feather board charges it from the same micro-USB port, while the tag is switched off.
- The double-pole switch at the front has two positions:
  - **Off (charge)**: one pole ties the EN pins of the charger/booster and of the Feather to ground. This stops the 5 V supply of the Raspberry Pi and the Feather's 3.3 V regulator. The Linkit's ground is open, so the Linkit is off too. The other pole connects the micro-USB 5 V line to the Feather's USB pin, so the Feather charges the LiPo battery while the charger/booster charges the 18650 cells.
  - **On**: the EN pins are released and every board starts. The switch closes the Linkit's ground and disconnects the Feather's USB pin from the micro-USB port. With a cable plugged in, the 18650 cells still charge, but the LiPo battery does not.
- A diode between the switch and the Feather's USB pin stops the Feather's own USB port, when it is plugged into a computer, from feeding the micro-USB 5 V line. It is a 1N5817 Schottky diode: its low voltage drop (about 0.3 V) lets the Feather charge the LiPo battery fully. The first tags used a 1N4007, whose drop of about 0.8 V can stop the charge early.

## Data links

| Link | Between | Details |
|---|---|---|
| I2C | Raspberry Pi and Bar30, ICM20948 | Sensor reading by [`datalogger.py`](../firmware/raspberry-pi/datalogger.py) |
| CSI ribbon | Raspberry Pi and camera | Video by [`record_video.py`](../firmware/raspberry-pi/record_video.py) |
| Wi-Fi | Raspberry Pi and a phone hotspot | VNC for setup, SFTP for data download |
| I2C, address 0x42 | Linkit (connector J5) and Feather | GNSS fix, 21-byte frame with checksum. The Feather is the I2C slave. |
| Wake line | Linkit J5 EXT1_GPIO3 to Feather pin 5 | High while the Linkit talks to the Feather, which sleeps the rest of the time |
| Argos | Linkit to satellites | Position processed by CLS and shown on its web portal |
| LoRa | Feather to handheld receiver | Text message with the position, sent on each new fix and repeated every 10 minutes |

The details of the Linkit-to-Feather link are in [LORA-SYNC.md](https://github.com/Fondation-Octopus/CLS-Argos-Linkit-CORE/blob/master/LORA-SYNC.md) in the Linkit repository.

## Wiring

The [electrical schematic](../hardware/drawings/electrical-schematic.pdf) shows the circuit: how each board is powered, what the switch does, and the I2C buses. Use it to understand or check the circuit.

![Electrical schematic](images/electrical-schematic.png)

The [wiring diagram](../hardware/drawings/wiring-diagram.pdf) shows the same connections as they are built, with the length of each wire.

![Wiring diagram](images/wiring-diagram.png)

The small drawing on the left is a front view of the electronics chassis with its four cable passages: **A** and **B** on the Raspberry Pi side, **C** and **D** on the battery side. The letter next to a wire length tells you which passage the wire goes through. The teal board at the bottom left, with the Argos and GNSS antennas, is the Linkit board; the Feather is at the top.

## Deployment sequence

1. On land, charge the batteries, switch on, check that a GNSS position reaches the LoRa receiver.
2. Over Wi-Fi, take a test photo, start the sensor logger and schedule the video.
3. Attach the tag to the cradle on the turtle's shell with the elastic band and the galvanic time release, then release the turtle.
4. The Raspberry Pi records 1-hour video files and sensor data until its batteries are empty (about 12 hours). It does not shut down cleanly: the battery protection circuit cuts its power, so the last video file, and in the worst case the microSD card, can be damaged.
5. The galvanic release dissolves. The tag floats and sends its position over Argos and LoRa. GNSS and Argos need the antennas out of the water: in rough seas, positions may only come in once the sea calms down.
6. The team finds the tag with the CLS portal and the handheld receiver, then downloads the data.

**Galvanic time release.** Remora uses Neptune Marine Products "1-day" releases, which matches the 12 hours of recording. Their dissolution time depends on the water temperature: in a test in sea water at 13 to 16 °C, one let go after 12 h 30. Count on 11 to 12 hours in winter and 10 to 11 hours in summer. 2-day releases exist for longer deployments.

<!-- TODO Q24: check the exact model reference of the releases -->

<!-- nav:footer -->
---

[Documentation index](README.md) · [2. Bill of materials →](02-bill-of-materials.md)
