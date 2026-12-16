#!/usr/bin/env python3
"""Remora sensor logger.

Logs the ICM20948 IMU (accelerometer, gyroscope, magnetometer) and the
Blue Robotics Bar30 (MS5837-30BA) pressure/temperature sensor to a CSV file
until the process is stopped. Each reading is followed by a 0.1 s pause: with
the time the sensors take to answer, this gives about 5.5 rows per second.

Only one logger runs at a time: a second instance (for example started by the
control panel while the boot-time logger is already running) exits at once.
"""

import csv
import fcntl
import os
import sys
import time

import ms5837
from icm20948 import ICM20948

from remora_config import DATALOG_DIR, UNIT_ID

SAMPLE_PERIOD_S = 0.1
LOCK_FILE = "/tmp/remora-datalogger.lock"

# Single-instance lock, released automatically when the process ends
lock = open(LOCK_FILE, "w")
try:
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
except OSError:
    print("Sensor logger already running")
    sys.exit(0)

# The ICM20948 answers at 0x68, or at 0x69 if its address jumper is changed
imu = None
for address in (0x68, 0x69):
    try:
        imu = ICM20948(i2c_addr=address)
        break
    except Exception:
        pass
if imu is None:
    print("Unable to find the ICM20948 IMU at 0x68 or 0x69")
    sys.exit(1)

psensor = ms5837.MS5837_30BA()

# Initialise the Bar30 sensor
if not psensor.init():
    print("Unable to initialise the Bar30 (MS5837-30BA) sensor")
    sys.exit(1)

print("SENSORS RECORDING")

# Create the CSV file
os.makedirs(DATALOG_DIR, exist_ok=True)
now = time.strftime("%y_%m_%d_%H_%M")
filename = os.path.join(DATALOG_DIR, f"datalog_{UNIT_ID}_{now}.csv")
# Never overwrite an existing log (the clock can go back after a restart)
n = 1
while os.path.exists(filename):
    filename = os.path.join(DATALOG_DIR, f"datalog_{UNIT_ID}_{now}_{n}.csv")
    n += 1
csv_file = open(filename, "w")
csv_writer = csv.writer(csv_file)
csv_writer.writerow(["Timestamp", "Accel_X", "Accel_Y", "Accel_Z",
                     "Gyro_X", "Gyro_Y", "Gyro_Z",
                     "Mag_X", "Mag_Y", "Mag_Z",
                     "Pressure", "Temperature"])


def save_data(timestamp, accel, gyro, mag, pressure, temperature):
    """Write one row to the CSV file and flush it to disk."""
    csv_writer.writerow([timestamp, accel[0], accel[1], accel[2],
                         gyro[0], gyro[1], gyro[2],
                         mag[0], mag[1], mag[2],
                         pressure, temperature])
    csv_file.flush()


# Recording loop
while True:
    try:
        timestamp = time.time()

        # Pressure and temperature
        try:
            psensor.read()
            pressure = psensor.pressure()
            temperature = psensor.temperature()
        except Exception as sensors_error:
            print("Bar30 read failed, pressure and temperature unavailable:", sensors_error)
            pressure = None
            temperature = None

        # IMU
        try:
            x, y, z = imu.read_magnetometer_data()
            ax, ay, az, gx, gy, gz = imu.read_accelerometer_gyro_data()
        except Exception as imu_error:
            print("IMU read failed:", imu_error)
            x, y, z = None, None, None
            ax, ay, az, gx, gy, gz = None, None, None, None, None, None

        save_data(timestamp, (ax, ay, az), (gx, gy, gz), (x, y, z), pressure, temperature)

    except Exception as e:
        print("Error while recording data:", e)

    time.sleep(SAMPLE_PERIOD_S)
