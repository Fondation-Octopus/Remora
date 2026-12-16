# Remora V2: open-source video tag for sea turtles

<p align="center">
  <img src="docs/images/remora-on-loggerhead-turtle.jpg" alt="A loggerhead turtle swimming away with a Remora tag on its shell" width="80%">
</p>
<p align="center"><sub>Photo © Fondation Octopus</sub></p>

**Remora** is a recoverable, open-source tag that records HD video and sensor data while it rides on a sea turtle's shell. After a set time, a galvanic release frees the tag. It floats to the surface and sends its position over Argos (satellite) and LoRa (radio to a handheld receiver), so the team can find it and pick it up.

The [Octopus Foundation](https://www.octopusfoundation.org) develops Remora. This repository holds everything you need to build and use version 2: 3D models, drawings, wiring, bill of materials, Raspberry Pi software and the field guide.

## Key figures

| | |
|---|---|
| Enclosure | 175 mm long, 58 mm outer diameter (150 mm tube) |
| Weight in air | 585 g |
| Tested depth | 100 to 150 m (immersion test of the sealed enclosure; tube rated 200 m) |
| Video | 1080p, 25 fps, H.264, in 1-hour files |
| Recording time | About 12 hours, until the batteries are empty |
| Sensors | Depth and temperature (Bar30), 9-axis IMU (accelerometer, gyroscope, magnetometer) |
| Recovery | Galvanic time release, positive buoyancy, Argos + GNSS position, LoRa 434 MHz beacon |
| Parts cost | About 470 EUR for the tag without the Linkit board (ask CLS or Arribada for its price), and 130 EUR for the handheld LoRa receiver (2026 prices, see the [BOM](docs/02-bill-of-materials.md)) |

## How it works

```mermaid
flowchart LR
    subgraph Tag["Remora tag"]
        direction TB
        subgraph Logger["Data logger (2 x 18650)"]
            Pi["Raspberry Pi Zero 2 W"]
            Cam["Camera Module 3 Wide"]
            Bar30["Bar30 pressure/temperature"]
            IMU["ICM20948 IMU"]
            Cam --> Pi
            Bar30 -- I2C --> Pi
            IMU -- I2C --> Pi
        end
        subgraph Locator["Locator (LiPo 1000 mAh)"]
            Linkit["Linkit board<br/>Argos + GNSS"]
            Feather["Feather M0 RFM96<br/>LoRa 434 MHz"]
            Linkit -- "I2C + wake line" --> Feather
        end
    end
    Linkit -. "Argos satellites" .-> CLS["CLS / Argos web portal"]
    Feather -. "LoRa" .-> RX["Handheld receiver<br/>+ Yagi antenna"]
```

The tag has two independent electrical systems behind one front switch:

- **Data logger**: a Raspberry Pi Zero 2 W records video from the camera and logs depth, temperature and motion. You set it up over Wi-Fi (VNC) before deployment and download the data over SFTP after recovery.
- **Locator**: an Argos/GNSS [Linkit](https://github.com/Fondation-Octopus/CLS-Argos-Linkit-CORE) board sends the tag's position by satellite. On each GNSS fix it passes the position over I2C to an Adafruit Feather LoRa board, which broadcasts it to the handheld receiver.

<p align="center">
  <img src="docs/images/exploded-view.png" alt="Exploded view of Remora V2" width="70%">
</p>

## Repository layout

| Folder | Contents |
|---|---|
| [`docs/`](docs/) | Documentation (start with the [index](docs/README.md)), images, photos |
| [`hardware/3d-models/`](hardware/3d-models/) | STL files for the tag and the LoRa receiver case |
| [`hardware/drawings/`](hardware/drawings/) | Exploded view, threaded inserts, electrical schematic, wiring diagram, end cap layout, plywood cradle cutting plan (PDF) |
| [`hardware/bom/`](hardware/bom/) | Bill of materials (CSV) |
| [`firmware/raspberry-pi/`](firmware/raspberry-pi/) | Installation script, control panel, sensor logger and video recording scripts |
| [`firmware/lora/`](firmware/lora/) | LoRa transmitter and receiver (links to the Linkit repository) |
| [`tools/`](tools/) | Data analysis: dive profile plot, video with a clock |

## Documentation

The [documentation index](docs/README.md) lists every page with its sections. The pages are numbered in reading order:

| | Page | Contents |
|---|---|---|
| **Understand** | [1. How Remora works](docs/01-how-remora-works.md) | Parts, power, data links, deployment sequence |
| **Build** | [2. Bill of materials](docs/02-bill-of-materials.md) | Parts, suppliers and prices |
| | [3. Build the tag](docs/03-build-the-tag.md) | 3D printing, end cap, battery pack, wiring, sealing, float, cradle, receiver |
| | [4. Raspberry Pi software](docs/04-raspberry-pi-software.md) | Installation script and tests |
| | [5. Locator: Argos, GNSS and LoRa](docs/05-locator-argos-gnss-lora.md) | Linkit, LoRa transmitter and handheld receiver |
| **Use** | [6. Field guide](docs/06-field-guide.md) | One deployment, from charging to data download |
| | [7. Deployment checklist](docs/07-deployment-checklist.md) | Printable checklist |
| | [8. Data and analysis](docs/08-data-and-analysis.md) | File formats and [analysis tools](tools/README.md) |
| **Background** | [9. Project history](docs/09-project-history.md) | Versions, deployments, lessons learned |
| | [Photo gallery](docs/photos/README.md) | All the photos, by theme |

## Related repositories

- [Fondation-Octopus/CLS-Argos-Linkit-CORE](https://github.com/Fondation-Octopus/CLS-Argos-Linkit-CORE): Linkit firmware with the LoRa bridge used by Remora V2, and the Feather LoRa sketches.

## Status

Five V2 tags have been built (units 5 to 9). In 2024 and 2025, Remora tags were deployed four times on loggerhead turtles in Greece, and every tag was recovered with its video. The [history](docs/09-project-history.md) lists the deployments and what was learned from each.

Known limitations:

- GNSS and Argos need the antennas out of the water: in rough seas, the tag may send no position for hours.
- Argos positions can take several hours to reach the CLS portal.
- The data logger records for about 12 hours.
- The Raspberry Pi has no real-time clock: it needs the phone hotspot's internet connection to set its time.
- The Raspberry Pi is not shut down cleanly when its batteries run out: the battery protection cuts its power, which can damage the last video file or the microSD card.

Version 3 is in development.


## Contact

Questions, bug reports and suggestions: open an [issue](https://github.com/Fondation-Octopus/Remora/issues). More about the foundation and its projects: [octopusfoundation.org](https://www.octopusfoundation.org).

## License

- Hardware (`hardware/`): [CERN-OHL-S-2.0](LICENSES/CERN-OHL-S-2.0.txt)
- Software (`firmware/`, `tools/`): [MIT](LICENSES/MIT.txt)
- Documentation and photos: [CC BY-SA 4.0](LICENSES/CC-BY-SA-4.0.txt)

Details in [LICENSE.md](LICENSE.md).

## Credits

**Team**

- Quentin Orhant (independent): hardware and software R&D, documentation
- Andy Guinand (head of robotics, Octopus Foundation): testing, field deployments, documentation

**Partners**

- [CLS](https://www.cls-telemetry.com/)
- [Arribada Initiative](https://arribada.org/)
- Nikos Vallianos and Chanel Comis, Wildlife Sense
- Daniela Freggi
- Paolo Casale and Chiara Agabiti, University of Pisa

**Also contributed**

- Julien Pfyffer, Octopus Foundation: project follow-up and marine engineering expertise
- Philippe Henry, Octopus Foundation: marine engineering expertise
- Sébastien Rousseau, Octopus Foundation: marine engineering and waterproofing expertise
- Josh Witzmann, Wildlife Sense: tests and field deployments in the Argostoli lagoon

<p align="center">
  <a href="https://www.octopusfoundation.org"><img src="docs/images/octopus-foundation-logo.png" alt="Octopus Foundation" width="120"></a>
</p>
