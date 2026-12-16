# 2. Bill of materials

The full list, with weights and links, is in [`hardware/bom/remora-v2-bom.csv`](../hardware/bom/remora-v2-bom.csv). Prices are what the Octopus Foundation paid in 2025-2026, VAT included, for one unit. Several items (filament, resin, wire, paint) are bought in larger amounts than one tag needs. An empty cell means the value has not been recorded yet.

| Subsystem | Cost (EUR) |
|---|---:|
| Enclosure | 111.95 |
| Float | 17.00 |
| Shell cradle & release | 5.00 |
| Data logger (Raspberry Pi) | 246.46 |
| Positioning (Argos + GNSS + LoRa) | 85.33 |
| **Tag total, without the Linkit board** | **465.74** |
| Handheld LoRa receiver (one per team) | 127.55 |

The **Linkit Core rev 3.2** board (Argos + GNSS) is not sold in shops: ask [CLS](https://www.cls-telemetry.com/) or [Arribada](https://arribada.org/) for availability and price. You also need an Argos ID and a CLS subscription to receive the positions (see [Locator: Linkit board](05-locator-argos-gnss-lora.md#1-linkit-board)).

<!-- TODO Q20: references still missing: end cap O-rings (Q14), quantities of receiver inserts and screws -->

## Tag

### Enclosure

| Item | Specification | Qty | Unit price (EUR) | Supplier |
|---|---|---:|---:|---|
| Acrylic tube | [Watertight enclosure tube, 50 mm ID, cast acrylic, 150 mm long, rated 200 m](https://bluerobotics.com/store/watertight-enclosures/locking-series/wte-locking-tube-r1-vp/) | 1 | 35 | Blue Robotics |
| Rear end cap (3D-printed resin) | Siraya Tech Blu tough resin, Nylon Black | 1 | 10 | Siraya Tech |
| Electronics chassis (3D-printed) | PETG, white | 1 | 10 | Filimprimante3D |
| Window guard (3D-printed) | PETG, orange | 1 | 2 | Filimprimante3D |
| GNSS antenna extension (3D-printed) | PETG | 1 |  |  |
| Brass threaded inserts M2x4x3.5 | [Brass threaded insert M2x4x3.5 mm](https://www.amazon.fr/dp/B0DYNSSJRB) | 12 | 0.1 | Amazon |
| Stainless threaded inserts M3x6 | [Stainless steel (SUS303) threaded insert M3x6 mm](https://www.amazon.fr/dp/B07JN24YFF) | 4 | 0.5 | Amazon |
| Front window (clear end cap) | [Watertight enclosure end cap, 50 mm ID, optically clear acrylic, rated 600 m](https://bluerobotics.com/store/watertight-enclosures/locking-series/wte-end-cap-vp/) (comes with the screws that also hold the window guard) | 1 | 15 | Blue Robotics |
| Locking cord and handles | Spare Locking Cord and Handles | 2 | 1.5 | Blue Robotics |
| Anodised aluminium flange | [O-ring flange, 50 mm ID](https://bluerobotics.com/store/watertight-enclosures/locking-series/wte-flange-vp/) (front only: the rear end cap is printed) | 1 | 33.75 | Blue Robotics |
| End cap O-rings | Large O-rings, two per end cap (reference to be specified) | 4 |  |  |

### Float

| Item | Specification | Qty | Unit price (EUR) | Supplier |
|---|---|---:|---:|---|
| Float, part 1 | [Recreus Filaflex flexible filament, orange, 1.75 mm](https://www.filimprimante3d.fr/collections/filaflex-82a-original-recreus/products/filament-souple-recreus-fila-flex-orange-1-75-mm-500g) | 1 | 10 | Filimprimante3D |
| Float, part 2 | [Recreus Filaflex flexible filament, orange, 1.75 mm](https://www.filimprimante3d.fr/collections/filaflex-82a-original-recreus/products/filament-souple-recreus-fila-flex-orange-1-75-mm-500g) | 1 | 7 | Filimprimante3D |
| Incompressible foam pads | [Subsea Buoyancy Foam (R-3318)](https://bluerobotics.com/store/watertight-enclosures/buoyancy/float-r3318-r1/), pushed onto the acrylic tube | 12 |  | Blue Robotics |

### Shell cradle & release

| Item | Specification | Qty | Unit price (EUR) | Supplier |
|---|---|---:|---:|---|
| Shell cradle (laser-cut plywood) | 3 mm laser-cut plywood | 1 | 5 |  |
| Epoxy resin (shell bonding) | [3M two-part epoxy adhesive](https://www.3mfrance.fr/3M/fr_FR/p/d/b40066473/) | 1 |  | 3M |
| Elastic band | Standard rubber band | 1 |  |  |
| Galvanic time release | [Galvanic time release, Neptune Marine Products](https://www.go2marine.com/Neptune-Galvanic-Time-Release) | 1 |  |  |

### Data logger (Raspberry Pi)

| Item | Specification | Qty | Unit price (EUR) | Supplier |
|---|---|---:|---:|---|
| Raspberry Pi | [Raspberry Pi Zero 2 W](https://www.raspberrypi.com/products/raspberry-pi-zero-2-w/) | 1 | 26 | Amazon |
| Camera | [Raspberry Pi Camera Module 3 Wide](https://www.raspberrypi.com/products/camera-module-3/) | 1 | 42 | Amazon |
| microSD card | [SanDisk Extreme PRO 64 GB](https://www.amazon.fr/dp/B09X7BYSFG) | 1 | 16 | Amazon |
| USB connector | [MICROB USB BREAKOUT](https://www.digikey.fr/fr/products/detail/sparkfun-electronics/BOB-12035/5673780) | 1 | 2.75 | Digikey.fr |
| Power switch (DPDT) | [DPDT slide switch B1541](https://www.gotronic.fr/art-inverseur-bipolaire-b1541-4312.htm) | 1 | 0.35 | GoTronic |
| Camera ribbon cable | [Pi Zero MIPI-CSI camera ribbon](https://www.gotronic.fr/art-jeu-de-3-nappes-pour-pi-zero-et-pi-5-rb-cam-zero-35326.htm) | 1 | 3 | GoTronic |
| 18650 Li-ion cell | [Sony/Murata US18650VTC6 3000 mAh 30 A, button top](https://eu.nkon.nl/products/sony-murata-us18650-vtc6.html) | 2 | 6.95 | nkon.nl |
| Li-ion protection circuit | [TRU Components S-8261ABJMD-G3J2G protection module (one for both cells)](https://www.conrad.fr/fr/p/pmic-gestion-de-batterie-pile-tru-components-s-8261abjmd-g3j2g-155151-module-borne-a-souder-1-pc-s-1566413.html) | 1 | 2.99 | conrad |
| Charger / 5 V booster | [SPARKFUN LIPO CHARGER/BOOSTER](https://www.digikey.fr/fr/products/detail/sparkfun-electronics/PRT-14411/7725301) | 1 | 16.32 | Digikey.fr |
| Pressure & temperature sensor | [Bar30 High-Resolution 300m Depth/Pressure Sensor](https://bluerobotics.com/store/sensors-sonars-cameras/sensors/bar30-sensor-r1/) | 1 | 106.25 | Blue Robotics |
| IMU (9-DoF) | [Module ICM20948 9 DoF PIM448](https://www.gotronic.fr/art-module-icm20948-9-dof-pim448-31595.htm) | 1 | 16.9 | GoTronic |

### Positioning (Argos + GNSS + LoRa)

| Item | Specification | Qty | Unit price (EUR) | Supplier |
|---|---|---:|---:|---|
| LoRa module 433 MHz | [Adafruit Feather M0 RFM96 LoRa Radio - 433MHz (ref adafruit : 3179)](https://letmeknow.fr/fr/feather/1526-adafruit-feather-m0-rfm96-lora-433-mhz-7437237188141.html) | 1 | 42 | LetMeKnow |
| u.FL connector | [Adafruit u.FL SMT antenna connector](https://letmeknow.fr/fr/connecteurs/2448-adafruit-connecteur-d-antenne-fl-cms-4060137051036.html) | 1 | 0.9 | LetMeKnow |
| Diode | 1N5817 Schottky diode, 20 V 1 A, DO-41 | 1 |  |  |
| LiPo battery 1000 mAh | [3.7 V 1000 mAh LiPo battery with built-in protection circuit](https://www.gotronic.fr/art-accu-lipo-3-7-vcc-1000-mah-l753626-33360.htm) | 1 | 12.2 | GoTronic |
| JST BEC connector | 2-pin JST BEC connector pair, for the LiPo battery | 1 |  |  |
| Argos / GNSS board | Linkit Core rev 3.2 (ask CLS or Arribada) | 1 |  | CLS / Arribada |
| SMA to u.FL cable, 5 cm (Argos antenna) | SMA to u.FL cable, 5 cm, CAB161RF-050-A-1 | 1 |  |  |
| SMA to u.FL cable, 10 cm (LoRa antenna) | [2072-CAB412RF-0100-A-1-E-ND](https://www.digikey.fr/fr/products/detail/gradconn/CAB412RF-0100-A-1-E/22251137) | 1 | 13.5 | Digikey.fr |
| GNSS antenna | [Quectel YCGO005AA passive GNSS patch antenna, with its 10 cm u.FL cable (the Linkit needs a passive antenna, without LNA)](https://www.digikey.fr/fr/products/detail/quectel/YCGO005AA/17101870) | 1 | 1.73 | Digikey.fr |
| Argos antenna | Badland SMAM antenna with memory whip, no sleeve (SMAMMEMNAKED), 401 MHz | 1 | 7.5 | Badland |
| LoRa antenna | Badland SMAM antenna with memory whip, no sleeve (SMAMMEMNAKED), 433 MHz | 1 | 7.5 | Badland |

### Consumables

| Item | Specification | Qty | Unit price (EUR) | Supplier |
|---|---|---:|---:|---|
| Spray paint, orange | Montana M94, fluo orange | 1 |  |  |
| Spray paint, white | Montana M94, white | 1 |  |  |
| Silicone grease |  | 1 |  | Blue Robotics |
| Silicone wire 30 AWG | [Silicone-insulated wire 30 AWG](https://www.amazon.fr/dp/B07G712DY4) | 1 |  |  |
| Silicone wire 24 AWG | [Silicone-insulated wire 24 AWG](https://www.amazon.fr/dp/B07G72FZCR) | 1 |  |  |
| Stainless screws M2x5 | Stainless steel M2x5 screws, for the 12 brass inserts of the chassis | 12 |  |  |
| Stainless screws M3x8 | Stainless steel M3x8 screws, fixing the chassis to the 4 stainless inserts of the rear end cap | 4 |  |  |
| Nickel strip 8 x 0.1 mm | [Pure nickel strip 8 x 0.1 mm](https://www.amazon.fr/dp/B09BCH9J5H) | 1 |  |  |
| Sikaflex sealant |  | 1 |  |  |
| Copper tape | Adhesive copper tape, to shield the GNSS antenna | 1 |  |  |
| Epoxy resin (sealing) | Fast-setting epoxy in a syringe, and laminating/casting epoxy resin, for the antennas and the GNSS antenna extension | 1 |  |  |

## Handheld LoRa receiver

One receiver is enough for a team. Pin assignments are in [Locator: handheld receiver](05-locator-argos-gnss-lora.md#3-handheld-receiver).

| Item | Specification | Qty | Unit price (EUR) | Supplier |
|---|---|---:|---:|---|
| LoRa module 433 MHz | [Adafruit Feather M0 RFM96 LoRa Radio - 433MHz (ref adafruit : 3179)](https://www.adafruit.com/product/3179) | 1 | 42 |  |
| Display | [TFT FeatherWing - 2.4" 320x240 Touchscreen](https://www.adafruit.com/product/3315) | 1 | 35 |  |
| u.FL connector | [uFL SMT Antenna Connector](https://www.adafruit.com/product/1661) | 1 | 0.75 |  |
| SMA to u.FL cable | [SMA to uFL/u.FL/IPX/IPEX RF Adapter Cable](https://www.adafruit.com/product/851) | 1 | 4.8 |  |
| Yagi antenna 434 MHz | [Yagi antenna YAGI-434A](https://fr.farnell.com/lprs/yagi-434a/antenne-yagi-7-element-434mhz/dp/2096215) | 1 | 45 |  |
| Passive piezo buzzer | Standard passive piezo buzzer | 1 |  |  |
| USB power bank | Powerbank | 1 |  |  |
| Receiver case (3D-printed) | 3 parts, see hardware/3d-models/lora-receiver | 1 |  |  |
| Brass threaded inserts M3 | Heat-set brass inserts M3, for the receiver case (quantity to be specified) |  |  |  |
| Screws M3x8 | M3x8 screws, for the receiver case (quantity to be specified) |  |  |  |

<!-- nav:footer -->
---

[← 1. How Remora works](01-how-remora-works.md) · [Documentation index](README.md) · [3. Build the tag →](03-build-the-tag.md)
