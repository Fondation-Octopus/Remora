#!/usr/bin/env bash
# Install the Remora data logger software on a Raspberry Pi Zero 2 W.
#
# Run it on the Pi, as the user "pi", from this folder:
#   ./install.sh <unit-id>        for example: ./install.sh remora9
#
# It installs the system packages and Python libraries, enables I2C, VNC and
# USB gadget mode, copies the scripts to /home/pi, sets the unit ID and adds
# the desktop icon.
# Running it again is safe: it updates the scripts and keeps the data.
set -euo pipefail

UNIT_ID="${1:-}"
if [[ ! "$UNIT_ID" =~ ^[A-Za-z0-9_-]+$ ]]; then
    echo "Usage: $0 <unit-id>   (letters, digits, - and _ only, for example remora9)" >&2
    exit 1
fi
if [[ "$(id -un)" != "pi" || "$HOME" != "/home/pi" ]]; then
    echo "Run this script as the user 'pi' (the scripts expect /home/pi)." >&2
    exit 1
fi

SRC_DIR="$(cd "$(dirname "$0")" && pwd)"
DEST=/home/pi

echo "==> System packages"
sudo apt-get update
sudo apt-get install -y python3-pip python3-tk python3-smbus i2c-tools git rpicam-apps dnsmasq-base

echo "==> Python libraries (sensor drivers)"
# Raspberry Pi OS protects the system Python: install for the pi user only.
pip3 install --user --break-system-packages --upgrade \
    smbus2 icm20948 "git+https://github.com/bluerobotics/ms5837-python"

echo "==> Interfaces: I2C and VNC"
sudo raspi-config nonint do_i2c 0
sudo raspi-config nonint do_vnc 0

echo "==> USB gadget mode (data download over the front USB port)"
# The Pi shows up as a network adapter on the computer plugged into the front
# USB port, and gives it an address: the Pi is then reachable at 10.42.0.1.
BOOT=/boot/firmware
[[ -f "$BOOT/config.txt" ]] || BOOT=/boot
if ! grep -q "^dtoverlay=dwc2" "$BOOT/config.txt"; then
    printf '\n[all]\ndtoverlay=dwc2\n' | sudo tee -a "$BOOT/config.txt" > /dev/null
fi
if ! grep -q "modules-load=dwc2,g_ether" "$BOOT/cmdline.txt"; then
    sudo sed -i '1 s/$/ modules-load=dwc2,g_ether/' "$BOOT/cmdline.txt"
fi
if ! nmcli -t -f NAME connection show | grep -qx usb-gadget; then
    sudo nmcli connection add type ethernet ifname usb0 con-name usb-gadget \
        ipv4.method shared ipv6.method ignore connection.autoconnect yes > /dev/null
fi

echo "==> Limit the size of the system logs"
# A flood of log messages once filled a whole SD card (two 17 GB log files).
sudo mkdir -p /etc/systemd/journald.conf.d
printf '[Journal]\nSystemMaxUse=200M\n' | sudo tee /etc/systemd/journald.conf.d/remora.conf > /dev/null

echo "==> Scripts"
install -m 755 "$SRC_DIR/control_panel.py" "$SRC_DIR/datalogger.py" "$SRC_DIR/record_video.py" "$DEST/"
install -m 644 "$SRC_DIR/remora_config.py" "$DEST/"
sed -i "s/^UNIT_ID = .*/UNIT_ID = \"$UNIT_ID\"/" "$DEST/remora_config.py"

mkdir -p "$DEST/Desktop/Data/Camera" "$DEST/Desktop/Data/Datalog"
install -m 755 "$SRC_DIR/remora-control-panel.desktop" "$DEST/Desktop/"

echo
echo "Done. Unit ID: $UNIT_ID"
echo "Next steps:"
echo "  1. sudo reboot"
echo "  2. i2cdetect -y 1   (the Bar30 answers at 0x76, the ICM20948 at 0x68, or 0x69 if its jumper was changed)"
echo "  3. Open 'Remora Control Panel' on the desktop and run the tests of docs/04-raspberry-pi-software.md"
