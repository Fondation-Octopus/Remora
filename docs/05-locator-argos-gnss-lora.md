# 5. Locator: Argos, GNSS and LoRa

The locator has three parts:

| Part | Firmware | Where |
|---|---|---|
| Linkit board (Argos + GNSS) | Linkit Core firmware `v3.4.6-lora-sync` | [Release v3.4.6-lora-sync](https://github.com/Fondation-Octopus/CLS-Argos-Linkit-CORE/releases/tag/v3.4.6-lora-sync) of Fondation-Octopus/CLS-Argos-Linkit-CORE |
| Feather M0 RFM96 in the tag (LoRa transmitter) | `LoraSender.ino` | [`linkit-lora/LoraSender`](https://github.com/Fondation-Octopus/CLS-Argos-Linkit-CORE/tree/master/linkit-lora/LoraSender) |
| Feather M0 RFM96 in the handheld receiver | `LoraReceiver_piezo.ino` | [`linkit-lora/LoraReceiver_piezo`](https://github.com/Fondation-Octopus/CLS-Argos-Linkit-CORE/tree/master/linkit-lora/LoraReceiver_piezo) |

The Linkit and the transmitter Feather must run matching firmware: flash both whenever the I2C protocol changes. The full description of the link, with its timing and field tests, is in [LORA-SYNC.md](https://github.com/Fondation-Octopus/CLS-Argos-Linkit-CORE/blob/master/LORA-SYNC.md).

<!-- nav:toc -->
**On this page**

- [1. Linkit board](#1-linkit-board)
- [2. LoRa transmitter (in the tag)](#2-lora-transmitter-in-the-tag)
- [3. Handheld receiver](#3-handheld-receiver)
- [Radio settings](#radio-settings)
- [LoRa message format](#lora-message-format)
<!-- /nav:toc -->

## 1. Linkit board

1. Flash the firmware. Download `LinkIt_CORE_board_dfu-v3.4.6-lora-sync.zip` from the [v3.4.6-lora-sync release](https://github.com/Fondation-Octopus/CLS-Argos-Linkit-CORE/releases/tag/v3.4.6-lora-sync) and flash it over USB as described in [FLASH-DFU-USER.md](https://github.com/Fondation-Octopus/CLS-Argos-Linkit-CORE/blob/master/FLASH-DFU-USER.md). To build it yourself, follow [FLASH-PROCEDURE.md](https://github.com/Fondation-Octopus/CLS-Argos-Linkit-CORE/blob/master/FLASH-PROCEDURE.md). Upload the Feather sketches from the same release tag.
2. Configure the Argos and GNSS settings with the GenTracker app or [PyLinkit](https://github.com/arribada/CLS-Argos-Linkit-pylinkit), over Bluetooth. To enable Bluetooth, hold a strong magnet on the board's reed switch for about 3 seconds, until the LED turns blue (configuration state). With PyLinkit, `pylinkit --scan` finds the board and `pylinkit --device <address> --parmr params.txt` saves its current settings to a file.

How the Linkit runs on Remora:

- Remora has no immersion sensor, so GNSS and Argos run continuously, from switch-on to recovery.
- The Linkit takes a GNSS fix about every 10 minutes and passes each new fix to the LoRa transmitter.
- Deployments last one or two days, so send **one short Argos message** per position rather than 16 long ones (advice from CLS).
- Transmit all the time instead of waiting for the satellite pass predictions.

The details of the firmware and of the Linkit-to-LoRa link are in [LORA-SYNC.md](https://github.com/Fondation-Octopus/CLS-Argos-Linkit-CORE/blob/master/LORA-SYNC.md).

Argos positions can reach the CLS portal several hours late. With the Kinéis constellation, in service since 2025, a satellite passes over the Mediterranean every 12 to 16 minutes.

**Board and Argos access.** The Linkit Core rev 3.2 board is not sold in shops: contact [CLS](https://www.cls-telemetry.com/) or [Arribada](https://arribada.org/). To receive the positions you also need an Argos ID for each tag and an account on the CLS web portal: contact CLS to set them up.

## 2. LoRa transmitter (in the tag)

Install the [Arduino IDE](https://www.arduino.cc/en/software), the **Adafruit SAMD Boards** package and the libraries below. Select *Adafruit Feather M0 (SAMD21)* and upload `LoraSender.ino`.

The sketches were built with these versions:

| Package or library | Version | Used by |
|---|---|---|
| Adafruit SAMD Boards | 1.7.17 | both |
| RadioHead | 1.143.1 | both |
| Adafruit SleepyDog Library | 1.6.5 | transmitter |
| Arduino Low Power | 1.2.2 | transmitter |
| RTCZero (installed with Arduino Low Power) | 1.6.0 | transmitter |
| Adafruit GFX Library | 1.12.2 | receiver |
| Adafruit ILI9341 | 1.6.2 | receiver |
| Adafruit BusIO (installed with Adafruit GFX) | 1.17.3 | receiver |
| PeakDetection | 0.2.0 | receiver |

Wiring to the Linkit (connector J5):

| Feather M0 | Linkit J5 | Signal |
|---|---|---|
| SDA (pin 20) | EXT1_GPIO1 (nRF P1.14) | I2C data |
| SCL (pin 21) | EXT1_GPIO2 (nRF P1.13) | I2C clock |
| Pin 5 | EXT1_GPIO3 (nRF P1.01) | Wake line |

There is no ground wire on J5. The Linkit's ground joins the Feather's ground through the front switch, which turns the Linkit off by opening it: a ground wire on J5 would bypass the switch. See the [electrical schematic](../hardware/drawings/electrical-schematic.pdf).

What the transmitter does:

- On each new GNSS fix from the Linkit, it sends a LoRa message straight away, marked `N` (new).
- Between fixes, it repeats the last known position every 10 minutes, marked `R` (repeat). Do not shorten this interval much: in a test, one message every 10 seconds emptied the battery before the end of the deployment.
- It saves the first fix in flash memory, then at most one fix per hour (to spare the flash), so a reset does not lose the position: after a reset, the saved position can be up to one hour old.
- It sleeps between messages.

## 3. Handheld receiver

Install the same board package and the receiver libraries listed above, then upload `LoraReceiver_piezo.ino`. The parts are listed in the [bill of materials](02-bill-of-materials.md#handheld-lora-receiver).

| Feather M0 pin | Connected to |
|---|---|
| 8, 3, 4 | RFM96 radio (CS, IRQ, reset), on the Feather board |
| 9, 10 | TFT display (CS, DC), through the stacked TFT FeatherWing |
| SCK, MOSI, MISO | SPI bus shared by the radio and the display |
| 11 | Passive piezo buzzer (other leg to GND) |
| u.FL | Yagi antenna, through the SMA to u.FL cable |
| USB | Power bank |

<p align="center"><img src="photos/lora-receiver.jpg" alt="Handheld LoRa receiver showing the last position of the tag" width="60%"></p>

The screen shows the signal strength, the last position in large type, the age of the fix and the time since the last message. Each received message makes a beep. When the radio link is lost for more than 11 minutes, the time since the last message turns red.

## Radio settings

| Setting | Value |
|---|---|
| Frequency | 434.0 MHz |
| Spreading factor | 12 |
| Bandwidth | 62.5 kHz |
| Coding rate | 4/8 |
| Transmit power | 20 dBm |

> [!WARNING]
> 20 dBm is above what the 433 MHz short-range device band allows in many countries. In the European Union, this band (433.05 to 434.79 MHz) is limited in transmit power and duty cycle. Check the rules where you deploy, and lower the power in the `rf95.setTxPower(20, false)` call of `LoraSender.ino` if needed.

## LoRa message format

```
#<count> <N|R> <lat>,<lon> SV<satellites> F<fix type> A<fix age in s> <battery V>
#<count> <N|R> NOFIX A- <battery V>
```

Example: `#12 R 43.2000000,5.3000000 SV9 F3 A845 3.9`

`A-` means the fix age is not known, for example after a reset of the transmitter.

<!-- nav:footer -->
---

[← 4. Raspberry Pi software](04-raspberry-pi-software.md) · [Documentation index](README.md) · [6. Field guide →](06-field-guide.md)
