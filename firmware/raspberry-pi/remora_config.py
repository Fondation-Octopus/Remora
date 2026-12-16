"""Settings shared by the Remora Raspberry Pi scripts.

Set UNIT_ID once per tag (install.sh does it for you). It appears in the
control panel title and in the names of the photo, video and sensor files.
"""

UNIT_ID = "remora"

HOME_DIR = "/home/pi"
DATA_DIR = HOME_DIR + "/Desktop/Data"
VIDEO_DIR = DATA_DIR + "/Camera"
DATALOG_DIR = DATA_DIR + "/Datalog"

# Commands written to the pi user's crontab by the control panel
VIDEO_COMMAND = "python3 " + HOME_DIR + "/record_video.py"
LOGGER_COMMAND = "python3 " + HOME_DIR + "/datalogger.py"
# Wait after boot so that I2C and the clock are ready before logging starts
LOGGER_BOOT_DELAY_S = 30
