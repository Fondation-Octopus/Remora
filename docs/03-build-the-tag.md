# 3. Build the tag

This guide follows the build order. Part numbers refer to [How Remora works](01-how-remora-works.md#mechanical-parts), and the parts list is in the [bill of materials](02-bill-of-materials.md).

<!-- TODO Q30: review this guide step by step and add the missing details -->

<!-- nav:toc -->
**On this page**

- [1. 3D-printed parts](#1-3d-printed-parts)
- [2. Rear end cap](#2-rear-end-cap)
- [3. Battery pack](#3-battery-pack)
- [4. Wiring](#4-wiring)
- [5. Closing the enclosure](#5-closing-the-enclosure)
- [6. Float and paint](#6-float-and-paint)
- [7. Shell cradle](#7-shell-cradle)
- [8. Handheld LoRa receiver](#8-handheld-lora-receiver)
<!-- /nav:toc -->

## 1. 3D-printed parts

| File | Part | Material | Notes |
|---|---|---|---|
| [`window-guard.stl`](../hardware/3d-models/tag/window-guard.stl) | Window guard (1) | PETG, orange | |
| [`float-part-1.stl`](../hardware/3d-models/tag/float-part-1.stl) | Float, part 1 (6) | TPU (Recreus Filaflex 82A), orange | 100 % infill |
| [`float-part-2.stl`](../hardware/3d-models/tag/float-part-2.stl) | Float, part 2 (7) | TPU (Recreus Filaflex 82A), orange | 100 % infill |
| [`rear-end-cap.stl`](../hardware/3d-models/tag/rear-end-cap.stl) | Rear end cap (8) | SLA resin, Siraya Tech Blu tough resin, Nylon Black | Resin printer, see below |
| [`electronics-chassis-part-1.stl`](../hardware/3d-models/tag/electronics-chassis-part-1.stl) | Electronics chassis, part 1 (11) | PETG, white | |
| [`electronics-chassis-part-2.stl`](../hardware/3d-models/tag/electronics-chassis-part-2.stl) | Electronics chassis, part 2 (12) | PETG, white | |
| [`electronics-chassis-part-3.stl`](../hardware/3d-models/tag/electronics-chassis-part-3.stl) | Electronics chassis, part 3 (13) | PETG, white | |
| [`gps-antenna-extension.stl`](../hardware/3d-models/tag/gps-antenna-extension.stl) | GNSS antenna extension | PETG | See [step 2](#2-rear-end-cap) |

The PETG and TPU parts print with the usual settings of your slicer for these materials. Print the float parts with 100 % infill. Check that the chassis parts are flat: a slightly warped part does not fit in the tube.

**Resin end cap.** Place the supports where they will not spoil the sealing faces: they are hard to remove and leave marks. Sand the outer face, then post-cure the cap under UV for 30 to 40 minutes to reach full strength. The printed cap weighs about 33 g, plus 1.7 g for its four inserts. If the locking cord does not slide easily, enlarge its groove very slightly.

Put in the threaded inserts as shown on the [inserts drawing](../hardware/drawings/inserts.pdf):

- 12 brass M2 inserts in the electronics chassis, set with a soldering iron: 4 in the front part, 4 on top and 4 underneath the rear part. They take M2x5 stainless screws.
- 4 stainless M3 inserts in the rear end cap, screwed in (not heat-set). Four M3x8 stainless screws fix the chassis to them.

![Position of the threaded inserts](images/inserts.png)

|  |  |  |
|---|---|---|
| ![PETG filament](photos/3d-print-05.jpg) | ![Chassis part 3 on the printer](photos/3d-print-03.jpg) | ![Chassis parts 1 and 2](photos/3d-print-02.jpg) |
| *PETG filament* | *Chassis part 3 on the printer* | *Chassis parts 1 and 2* |
| ![Printing a float part in TPU](photos/buoys-04.jpg) | ![Front part with the camera in place](photos/3d-print-04.jpg) |  |
| *Printing a float part in TPU* | *Front part with the camera in place (prototype with a USB-C port; the tags use micro-USB)* |  |

|  |  |  |
|---|---|---|
| ![Setting an insert with a soldering iron](photos/inserts-02.jpg) | ![Chassis with its inserts](photos/inserts-04.jpg) | ![Inserts in the end cap](photos/inserts-01.jpg) |
| *Setting an insert with a soldering iron* | *Chassis with its inserts* | *Inserts in the end cap* |

## 2. Rear end cap

The rear end cap holds the two antennas, the Bar30 sensor and the GNSS antenna.

![Rear end cap layout](images/rear-end-cap-layout.png)

- **Argos antenna** (401 MHz, the longer one) and **LoRa antenna** (433 MHz, the shorter one): mount each through the cap with an SMA to u.FL cable, the u.FL connector facing down. Use a 5 cm cable for the Argos antenna and a 10 cm cable for the LoRa antenna.
- **Bar30 pressure and temperature sensor**: turn the nut so that the cables come out at the top.
- **GNSS antenna**: cable facing upwards. The printed **GNSS antenna extension** holds it above the cap. Use a **passive** antenna, without a low-noise amplifier: the Linkit does not work with active antennas. The Quectel YCGO005AA sits in the PETG extension, under about 1 mm of epoxy resin. It used to sit inside the resin cap: the extension receives better in rough seas.
- **Shield the GNSS antenna** from the Argos and LoRa antennas with copper tape. Without this shield, the GNSS antenna stopped working once inside the cap.
- Keep the Argos antenna cable **short (5 cm)**: longer cables gave poor GNSS and Argos results. The GNSS antenna connects to the Linkit with its own 10 cm u.FL cable.

**Sealing.** Seal the antenna feed-throughs with epoxy resin and Sikaflex. The GNSS antenna extension is bonded and sealed with epoxy resin as well. Let everything cure fully before the pressure test.

**Pressure test.** Test the sealed end caps before installing the electronics: close the tube with both end caps, the antennas and the pressure sensor only, and lower it to 100 to 150 m. Open it and check that no water got in.

|  |  |  |
|---|---|---|
| ![Two resin end caps after printing](photos/end-cap-03.jpg) | ![Inside of the cap: SMA cables, Bar30 cable, M3 inserts](photos/end-cap-09.jpg) | ![Antennas and Bar30 mounted](photos/end-cap-04.jpg) |
| *Two resin end caps after printing* | *Inside of the cap: SMA cables, Bar30 cable, M3 inserts* | *Antennas and Bar30 mounted* |
| ![Sikaflex sealant](photos/end-cap-10.jpg) | ![Sealed antennas, end cap on the tube](photos/end-cap-05.jpg) | ![Rear end cap, other side](photos/end-cap-08.jpg) |
| *Sikaflex sealant* | *Sealed antennas, end cap on the tube* | *Rear end cap, other side* |

## 3. Battery pack

The data logger runs on two Sony VTC6 18650 cells **in parallel**, joined by spot-welded nickel strip (8 x 0.1 mm). One S-8261 protection module protects both cells: it goes between the pack and the SparkFun charger/booster. The 1000 mAh LiPo battery of the locator has its own built-in protection. Use 24 AWG wire for the 18650 pack.

The 1000 mAh LiPo battery of the locator plugs in with a 2-pin JST BEC connector, so that it can be disconnected.

> [!CAUTION]
> Li-ion cells can catch fire if they are mistreated.
> - Before joining the two cells in parallel, charge or discharge them to the same voltage (within about 0.05 V): otherwise a large current flows from one to the other.
> - Join the nickel strip to the cells by spot welding only. Do not solder directly on a cell: the heat damages it.
> - Insulate the pack so that no bare metal can touch the other boards, and never leave a pack charging unattended.

|  |  |  |
|---|---|---|
| ![Nickel strip spot-welded on a cell](photos/cell-08.jpg) | ![Nickel strip and wire on the chassis](photos/cell-12.jpg) | ![Battery compartment of the chassis](photos/cell-01.jpg) |
| *Nickel strip spot-welded on a cell* | *Nickel strip and wire on the chassis* | *Battery compartment of the chassis* |
| ![Sliding a cell into the chassis](photos/cell-09.jpg) | ![Cell in place, with its nickel strip](photos/cell-10.jpg) | ![Cell end and contact](photos/cell-11.jpg) |
| *Sliding a cell into the chassis* | *Cell in place, with its nickel strip* | *Cell end and contact* |

## 4. Wiring

Follow the [wiring diagram](../hardware/drawings/wiring-diagram.pdf). It gives the length of every wire. The [electrical schematic](../hardware/drawings/electrical-schematic.pdf) shows the same circuit in a form that is easier to check. Use 30 AWG silicone wire for all signals and 24 AWG only for the 18650 pack.

The small drawing on the left of the diagram is a front view of the electronics chassis. It shows four cable passages: **A** and **B** on the Raspberry Pi side, **C** and **D** on the battery side. A letter next to a wire length tells you which passage the wire goes through.

![Wiring diagram](images/wiring-diagram.png)

Glue the camera mount firmly with epoxy: on one tag it came loose and the video was blurred.

The diode in front of the Feather (cathode towards the Feather's USB pin) stops the Feather's own USB port from feeding the front micro-USB line when the Feather is plugged into a computer. Use a 1N5817 Schottky diode: its low voltage drop (about 0.3 V) lets the Feather charge the LiPo battery fully. The first tags were built with a 1N4007, as in the photos below; its drop of about 0.8 V can stop the charge before the battery is full.

Only three wires go to the Linkit J5 connector: SDA, SCL and the wake line. Do not add a ground wire there: the Linkit's ground goes through the front switch, and opening it is how the switch turns the Linkit off.

The IMU and the Bar30 are supplied from pin 4 (5 V) of the Raspberry Pi. Neither pulls SDA or SCL up to 5 V, so the Pi's 3.3 V inputs are safe. Both sensors also run from pin 1 (3.3 V), which removes any risk: it is the safer choice on a new build.

The Linkit-to-Feather connections are listed in [Locator: LoRa transmitter](05-locator-argos-gnss-lora.md#2-lora-transmitter-in-the-tag).

The photos follow the build order: the locator boards first, then the data logger, then the battery side.

|  |  |  |
|---|---|---|
| ![Soldering the u.FL connector on the Feather](photos/wiring-03.jpg) | ![Feather wiring, with the 1N4007 diode](photos/wiring-04.jpg) | ![Feather wired to the Linkit J5 connector](photos/wiring-15.jpg) |
| *Soldering the u.FL connector on the Feather* | *Feather wiring, with the 1N4007 diode* | *Feather wired to the Linkit J5 connector* |
| ![Linkit with its GNSS antenna and Argos cable](photos/wiring-05.jpg) | ![Linkit connected to the end cap for a test](photos/wiring-10.jpg) | ![Raspberry Pi wired to the IMU and the Bar30](photos/wiring-06.jpg) |
| *Linkit with its GNSS antenna and Argos cable* | *Linkit connected to the end cap for a test* | *Raspberry Pi wired to the IMU and the Bar30* |
| ![Front part: wires through the passages](photos/wiring-08.jpg) | ![Power switch soldered](photos/wiring-07.jpg) | ![Charger/booster in the chassis](photos/wiring-09.jpg) |
| *Front part: wires through the passages* | *Power switch soldered* | *Charger/booster in the chassis* |
| ![Raspberry Pi and camera in the chassis](photos/wiring-12.jpg) | ![Raspberry Pi and Feather in place](photos/wiring-13.jpg) | ![Feather LoRa board above the Raspberry Pi](photos/lora-board.jpg) |
| *Raspberry Pi and camera in the chassis* | *Raspberry Pi and Feather in place* | *Feather LoRa board above the Raspberry Pi* |
| ![Linkit mounted on the chassis](photos/wiring-11.jpg) | ![Chassis side view with the GNSS antenna](photos/wiring-02.jpg) | ![LiPo battery on top of the 18650 cells](photos/wiring-14.jpg) |
| *Linkit mounted on the chassis* | *Chassis side view with the GNSS antenna* | *LiPo battery on top of the 18650 cells* |
| ![Battery side: LiPo battery and charger/booster](photos/wiring-01.jpg) |  |  |
| *Battery side: LiPo battery and charger/booster* |  |  |

## 5. Closing the enclosure

Before closing a new tag for the first time, install the [Raspberry Pi software](04-raspberry-pi-software.md) and flash the [locator](05-locator-argos-gnss-lora.md), while the boards are still easy to reach.

Each end cap has two O-rings. Clean them, check them for damage and grease them with silicone grease every time you close the tube. Then push the end caps fully home and put the locking cords in place.

|  |  |  |
|---|---|---|
| ![Front flange with its O-rings](photos/end-cap-02.jpg) | ![End cap in the tube: O-rings and cables](photos/end-cap-06.jpg) | ![Front window and chassis in the tube](photos/general-14.jpg) |
| *Front flange with its O-rings* | *End cap in the tube: O-rings and cables* | *Front window and chassis in the tube* |
| ![Closed tag, Raspberry Pi side](photos/general-15.jpg) | ![Closed tag, Linkit side](photos/general-16.jpg) | ![Closed tag, battery side](photos/general-17.jpg) |
| *Closed tag, Raspberry Pi side* | *Closed tag, Linkit side* | *Closed tag, battery side* |

## 6. Float and paint

The two TPU float parts fit around the tube. Incompressible foam pads, pushed onto the acrylic tube, add buoyancy. They can be held in place with silicone sealant.

The rear end cap and the antennas can be painted fluorescent orange (Montana M94) so that the tag is easier to spot at sea.

|  |  |  |
|---|---|---|
| ![Foam pads inside the float ring](photos/buoys-03.jpg) | ![Float ring with its foam pads](photos/buoys-02.jpg) | ![Float parts fitted on tubes](photos/buoys-01.jpg) |
| *Foam pads inside the float ring* | *Float ring with its foam pads* | *Float parts fitted on tubes* |

## 7. Shell cradle

Cut the cradle from 3 mm plywood with the [cutting plan](../hardware/drawings/shell-cradle-plywood-3mm.pdf). It is bonded to the turtle's shell with epoxy, and the tag is held on it with an elastic band and the galvanic time release.

| | |
|---|---|
| ![Cutting plan of the plywood cradle, page 1](images/shell-cradle-plywood-3mm-page1.png) | ![Cutting plan of the plywood cradle, page 2](images/shell-cradle-plywood-3mm-page2.png) |

The cradle is meant for one deployment. After three weeks in salt water, its outer layers soften and the small interlocking tabs become fragile.

|  |  |  |
|---|---|---|
| ![Laser-cut plywood cradle parts](photos/shell-cradle-laser-cut.jpg) | ![Tag on its cradle, ready for attachment](photos/mission-02.jpg) | ![Tag attached to a loggerhead's shell](photos/mission-03.jpg) |
| *Laser-cut plywood cradle parts* | *Tag on its cradle, ready for attachment* | *Tag attached to a loggerhead's shell* |

So far, Remora has been used on loggerhead turtles (*Caretta caretta*).

## 8. Handheld LoRa receiver

Print the three case parts in [`hardware/3d-models/lora-receiver/`](../hardware/3d-models/lora-receiver/) and put the threaded inserts in. Stack the TFT FeatherWing on the Feather M0 RFM96, solder the passive piezo buzzer between pin 11 and GND, and connect the Yagi antenna to the u.FL connector with the SMA to u.FL cable. The receiver runs from a USB power bank.

The pins used, and how to flash the receiver, are in [Locator: handheld receiver](05-locator-argos-gnss-lora.md#3-handheld-receiver).

More photos, including field work, are in the [photo gallery](photos/README.md).

<!-- nav:footer -->
---

[← 2. Bill of materials](02-bill-of-materials.md) · [Documentation index](README.md) · [4. Raspberry Pi software →](04-raspberry-pi-software.md)
