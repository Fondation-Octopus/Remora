# LoRa transmitter and receiver

The Arduino sketches for the two Adafruit Feather M0 RFM96 boards live in the Linkit firmware repository, next to the Linkit code they talk to:

| Sketch | Board | Link |
|---|---|---|
| `LoraSender.ino` | Feather inside the tag, I2C slave of the Linkit | [linkit-lora/LoraSender](https://github.com/Fondation-Octopus/CLS-Argos-Linkit-CORE/tree/master/linkit-lora/LoraSender) |
| `LoraReceiver_piezo.ino` | Handheld receiver with TFT screen and buzzer | [linkit-lora/LoraReceiver_piezo](https://github.com/Fondation-Octopus/CLS-Argos-Linkit-CORE/tree/master/linkit-lora/LoraReceiver_piezo) |
| Test sketches | | [linkit-lora/tests](https://github.com/Fondation-Octopus/CLS-Argos-Linkit-CORE/tree/master/linkit-lora/tests) |

Keeping them in one place ensures the Linkit and Feather firmware always match. Setup and wiring: see [Locator: Argos, GNSS and LoRa](../../docs/05-locator-argos-gnss-lora.md).
