# 9. Project history

Remora tags are numbered in build order. This page sums up the project logbook: what was built, where it was used, and what was learned along the way.

<!-- nav:toc -->
**On this page**

- [Version 0.1 (2023): units 1 to 5](#version-01-2023-units-1-to-5)
- [Version 1 (2024): units 3 and 4 upgraded](#version-1-2024-units-3-and-4-upgraded)
- [Version 2 (end of 2024 to 2026): units 5 to 9](#version-2-end-of-2024-to-2026-units-5-to-9)
- [Version 3 (in development)](#version-3-in-development)
<!-- /nav:toc -->

## Version 0.1 (2023): units 1 to 5

- Raspberry Pi Zero 2 W data logger, Arribada Horizon board for Argos and GNSS, aluminium end caps, Adafruit Feather LoRa beacon.
- **June 2023, Argostoli (Kefalonia, Greece)**: first test of unit 1. The tag sent Argos positions, but some water got in.
- **July 2023, Lampedusa (Italy)**: units 1 and 2 were lost.
- **End of 2023**: spectrum analyses with a software-defined radio showed that the LoRa and Argos signals did not disturb each other, and that the aluminium end cap was not the problem. The Horizon errors came from interference between its GNSS board and its ARTIC R2 board: turning the small ARTIC board over fixed them.
- A 3-week test in salt water showed that the 3 mm plywood cradle holds well, although its outer layers soften and its small interlocking tabs weaken after a few days.

## Version 1 (2024): units 3 and 4 upgraded

- The Adafruit PowerBoost caused short power cuts that crashed the Raspberry Pi. It was replaced by the SparkFun LiPo Charger/Booster.
- The 18650 cells could be discharged far too deep (below 1 V). Protection circuits were added: charging now stops at 4.26 V and discharge at 3.22 V.
- Galvanic release test in sea water at 13 to 16 °C: a 1-day release let go after 12 h 30.
- Pressure tests in Lake Geneva: 15 min at 50 m, then 3 x 15 min at 100 m, with no water inside.
- First rear end caps printed in SLA resin (Formlabs Tough 2000, then Siraya Tech Blu tough resin). A resin cap weighs 33 g, against 62 g for the aluminium cap and its window. It passed 15 min at 100 m.
- **January 2024, Argostoli lagoon**: a test on a turtle was stopped because of Wi-Fi connection problems with the tag.
- **25 July 2024, Argostoli lagoon**, with Wildlife Sense: unit 3 was attached to a turtle released at 8:45. The tag came off at about 19:30 and was recovered at about 20:30.
- Unit 4 was handed over to the University of Pisa team in Italy.

## Version 2 (end of 2024 to 2026): units 5 to 9

Main changes:

- Linkit board (Argos and GNSS on one board) instead of the Horizon board.
- GNSS antenna inside the resin rear end cap. The Linkit needs a passive GNSS antenna, without a low-noise amplifier: the Quectel YCGO005AA works through 4 mm of resin, with positions better than 10 m.
- Front switch and micro-USB port, so the tag can be charged and the data downloaded without removing the chassis.
- Better cable routing in a new 3D-printed chassis.
- LoRa beacon synchronised with the Linkit, and a handheld receiver with a screen.

Events:

- **Autumn 2024**: units 6 and 7 sent no GNSS positions at first. Three changes fixed it: a 5 cm u.FL to SMA extension for the Argos antenna, sending one short Argos message instead of 16 long ones, and testing away from buildings. Both units then passed 2 x 15 min at 100 m.
- **March 2025, Argostoli**: unit 6 was attached to a large male loggerhead. After fights with other turtles, the tag was pushed off its cradle, drifted, washed up on a beach, sent a GNSS position and was recovered. The first hour of video was lost: the Pi's clock went back after a restart and the new video overwrote the first file. The scripts now never overwrite a file.
- **June 2025, Kefalonia**: unit 6 was attached to two loggerheads that came to nest at night. The first tag was found thanks to its GNSS position in a calm sea. For the second, wind and waves prevented any GNSS position until the evening: the tag was found with binoculars after a 9-hour search. The LoRa beacon was not received on either deployment.
- **2025**: unit 8 built. A new LoRa firmware reached 15 km in line of sight. The Argos system moved to the new Kinéis constellation, with a revisit time of 12 to 16 minutes in the Mediterranean.
- **Early 2026**: the GNSS antenna of unit 8 stopped working once inside the end cap. Shielding it from the other antennas with copper tape fixed it. The Raspberry Pi scripts were rewritten for the `rpicam` camera tools.
- **May-June 2026**: unit 9 built, with removable batteries and the Linkit-to-LoRa link: the LoRa beacon now sends the GNSS positions directly to the handheld receiver. Final test: 12 h 30 of video, and GNSS and Argos positions received throughout.

## Version 3 (in development)

Fully 3D-printed resin body with a more hydrodynamic shape, positive buoyancy even if a seal partly fails, and a larger rear volume to keep the antennas out of the water.

<!-- nav:footer -->
---

[← 8. Data and analysis](08-data-and-analysis.md) · [Documentation index](README.md) · [Photo gallery →](photos/README.md)
