# 7. Deployment checklist

Print one copy per deployment and tick each line. The steps are described in the [field guide](06-field-guide.md).

| | |
|---|---|
| Date | |
| Site | |
| Tag (unit ID) | |
| Argos ID | |
| Turtle (species, ID, carapace length) | |
| Team | |

## The day before

- [ ] Permits for the turtle work available on site
- [ ] Batteries fully charged overnight (data logger and locator), charge checked in the morning
- [ ] microSD card: old data downloaded and deleted, enough free space for the planned recording time
- [ ] O-rings clean, undamaged and greased
- [ ] Antennas, Bar30 and GNSS antenna extension: seals intact, no cracks in the epoxy
- [ ] Copper tape shield around the GNSS antenna in place
- [ ] Galvanic time release chosen for the planned duration (1-day: about 12 h, less in warm water). Model: ______
- [ ] Shell cradle cut, elastic band ready, epoxy and tools packed
- [ ] Handheld receiver: power bank charged, Yagi antenna, beep works
- [ ] Phone: hotspot set up, mobile data available, VNC Viewer installed
- [ ] Access to the CLS portal checked

## On site, before attachment

- [ ] Tag switched on, green light of the Raspberry Pi blinking
- [ ] First GNSS position received on the handheld receiver. Locator battery voltage: ______ V
- [ ] VNC connection to the Pi
- [ ] Test photo taken: camera angle checked against the shell and the turtle's head
- [ ] Sensor recording started: CSV file growing in `Data/Datalog`
- [ ] Video scheduled: `.h264` file growing in `Data/Camera`. First video started at ______
- [ ] VNC disconnected
- [ ] Front window fully seated, O-rings clean and greased, locking cord in place

## Attachment and release

- [ ] Cradle bonded to the shell, epoxy cured
- [ ] Tag on the cradle, elastic band and galvanic time release in place
- [ ] Tag firmly held, nothing in front of the camera window
- [ ] Release time: ______ Release position: ______

## Recovery

- [ ] Expected release time of the tag: ______
- [ ] Argos positions checked on the CLS portal
- [ ] Tag found with the handheld receiver. Time and position: ______
- [ ] Rinsed in fresh water, switched off, charging
- [ ] Recording disabled in the control panel as soon as the Pi is reachable, then data downloaded

<!-- nav:footer -->
---

[← 6. Field guide](06-field-guide.md) · [Documentation index](README.md) · [8. Data and analysis →](08-data-and-analysis.md)
