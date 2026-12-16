# Remora V2 documentation

The pages are numbered in reading order: read them in sequence to build a first tag, or jump to the part you need.

## Where to start

| I want to… | Read |
|---|---|
| understand how the tag works | [1. How Remora works](01-how-remora-works.md) |
| build a tag | [2. Bill of materials](02-bill-of-materials.md), then [3](03-build-the-tag.md), [4](04-raspberry-pi-software.md) and [5](05-locator-argos-gnss-lora.md) |
| deploy a tag on a turtle | [6. Field guide](06-field-guide.md) and the printable [7. Deployment checklist](07-deployment-checklist.md) |
| work with the recorded data | [8. Data and analysis](08-data-and-analysis.md) |

## Understand

### [1. How Remora works](01-how-remora-works.md)

The mechanical and electronic parts, how they are powered and connected, and what happens during a deployment.

<sub>[Mechanical parts](01-how-remora-works.md#mechanical-parts) · [Electronic parts](01-how-remora-works.md#electronic-parts) · [Power](01-how-remora-works.md#power) · [Data links](01-how-remora-works.md#data-links) · [Wiring](01-how-remora-works.md#wiring) · [Deployment sequence](01-how-remora-works.md#deployment-sequence)</sub>

## Build

### [2. Bill of materials](02-bill-of-materials.md)

Every part, with its supplier and price, grouped by subsystem.

<sub>[Tag](02-bill-of-materials.md#tag) · [Handheld LoRa receiver](02-bill-of-materials.md#handheld-lora-receiver)</sub>

### [3. Build the tag](03-build-the-tag.md)

3D printing, rear end cap, battery pack, wiring, sealing, float, shell cradle and handheld receiver, with photos of each step.

<sub>[3D-printed parts](03-build-the-tag.md#1-3d-printed-parts) · [Rear end cap](03-build-the-tag.md#2-rear-end-cap) · [Battery pack](03-build-the-tag.md#3-battery-pack) · [Wiring](03-build-the-tag.md#4-wiring) · [Closing the enclosure](03-build-the-tag.md#5-closing-the-enclosure) · [Float and paint](03-build-the-tag.md#6-float-and-paint) · [Shell cradle](03-build-the-tag.md#7-shell-cradle) · [Handheld LoRa receiver](03-build-the-tag.md#8-handheld-lora-receiver)</sub>

### [4. Raspberry Pi software](04-raspberry-pi-software.md)

Prepare the microSD card and install the recording software with one script.

<sub>[Operating system](04-raspberry-pi-software.md#1-operating-system) · [Install the Remora software](04-raspberry-pi-software.md#2-install-the-remora-software) · [Test](04-raspberry-pi-software.md#3-test) · [How the scripts work](04-raspberry-pi-software.md#how-the-scripts-work)</sub>

### [5. Locator: Argos, GNSS and LoRa](05-locator-argos-gnss-lora.md)

Flash and configure the Linkit board, the LoRa transmitter and the handheld receiver.

<sub>[Linkit board](05-locator-argos-gnss-lora.md#1-linkit-board) · [LoRa transmitter (in the tag)](05-locator-argos-gnss-lora.md#2-lora-transmitter-in-the-tag) · [Handheld receiver](05-locator-argos-gnss-lora.md#3-handheld-receiver) · [Radio settings](05-locator-argos-gnss-lora.md#radio-settings) · [LoRa message format](05-locator-argos-gnss-lora.md#lora-message-format)</sub>

## Use

### [6. Field guide](06-field-guide.md)

One deployment step by step: charging, starting the recordings, release, finding the tag and downloading the data.

<sub>[Permits and animal welfare](06-field-guide.md#permits-and-animal-welfare) · [What you need](06-field-guide.md#what-you-need) · [Charge the batteries](06-field-guide.md#1-charge-the-batteries) · [Phone hotspot and VNC Viewer](06-field-guide.md#2-phone-hotspot-and-vnc-viewer) · [Switch on](06-field-guide.md#3-switch-on) · [Get a first GNSS position](06-field-guide.md#4-get-a-first-gnss-position) · [Connect with VNC](06-field-guide.md#5-connect-with-vnc) · [Start the recordings](06-field-guide.md#6-start-the-recordings) · [Check that data is being recorded](06-field-guide.md#7-check-that-data-is-being-recorded) · [Release the turtle](06-field-guide.md#8-release-the-turtle) · [Find the tag](06-field-guide.md#9-find-the-tag) · [After recovery](06-field-guide.md#10-after-recovery) · [Download the data](06-field-guide.md#11-download-the-data) · [Disable recording](06-field-guide.md#12-disable-recording) · [Troubleshooting](06-field-guide.md#troubleshooting)</sub>

### [7. Deployment checklist](07-deployment-checklist.md)

A printable checklist to take into the field.

<sub>[The day before](07-deployment-checklist.md#the-day-before) · [On site, before attachment](07-deployment-checklist.md#on-site-before-attachment) · [Attachment and release](07-deployment-checklist.md#attachment-and-release) · [Recovery](07-deployment-checklist.md#recovery)</sub>

### [8. Data and analysis](08-data-and-analysis.md)

The sensor log and video files, and the tools to plot a dive profile or add a clock to a video.

<sub>[Sensor log](08-data-and-analysis.md#sensor-log) · [Video](08-data-and-analysis.md#video) · [Analysis tools](08-data-and-analysis.md#analysis-tools)</sub>

## Background

### [9. Project history](09-project-history.md)

Versions, deployments and lessons learned since 2023.

<sub>[Version 0.1 (2023): units 1 to 5](09-project-history.md#version-01-2023-units-1-to-5) · [Version 1 (2024): units 3 and 4 upgraded](09-project-history.md#version-1-2024-units-3-and-4-upgraded) · [Version 2 (end of 2024 to 2026): units 5 to 9](09-project-history.md#version-2-end-of-2024-to-2026-units-5-to-9) · [Version 3 (in development)](09-project-history.md#version-3-in-development)</sub>

### [Photo gallery](photos/README.md)

All the photos of Remora V2, by theme.

<sub>[Field work](photos/README.md#field-work) · [Complete tags](photos/README.md#complete-tags) · [3D-printed parts and inserts](photos/README.md#3d-printed-parts-and-inserts) · [Rear end cap](photos/README.md#rear-end-cap) · [Battery pack](photos/README.md#battery-pack) · [Wiring](photos/README.md#wiring) · [Float and shell cradle](photos/README.md#float-and-shell-cradle) · [Handheld LoRa receiver](photos/README.md#handheld-lora-receiver)</sub>

## Other resources

| Where | What |
|---|---|
| [`hardware/drawings/`](../hardware/drawings/) | Exploded view, threaded inserts, wiring diagram, rear end cap layout and plywood cradle cutting plan (PDF) |
| [`hardware/3d-models/`](../hardware/3d-models/) | STL files of the tag and of the receiver case |
| [`hardware/bom/remora-v2-bom.csv`](../hardware/bom/remora-v2-bom.csv) | The bill of materials as a spreadsheet, with weights and links |
| [`firmware/raspberry-pi/`](../firmware/raspberry-pi/) | Installation script and Python scripts of the data logger |
| [`firmware/lora/`](../firmware/lora/) | Links to the LoRa sketches |
| [`tools/`](../tools/) | Analysis tools |
| [`examples/datalog-sample.csv`](examples/datalog-sample.csv) | Five minutes of sensor log, to try the tools |
| [CLS-Argos-Linkit-CORE](https://github.com/Fondation-Octopus/CLS-Argos-Linkit-CORE) | Linkit firmware with the LoRa bridge, and the Feather sketches |
