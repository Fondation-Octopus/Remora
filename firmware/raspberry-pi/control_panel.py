#!/usr/bin/env python3
"""Remora control panel, used in the field over VNC.

Takes a test photo, starts the sensor logger, schedules the hourly video
through the pi user's crontab and disables the scheduled recordings.
"""
import tkinter as tk
from tkinter import messagebox
import subprocess
import os
from datetime import datetime
import threading

from remora_config import UNIT_ID, VIDEO_COMMAND, LOGGER_COMMAND, LOGGER_BOOT_DELAY_S

# --- Configuration ---
DESKTOP_PATH = os.path.join(os.path.expanduser("~"), "Desktop")
LOGGER_BOOT_ENTRY = f"@reboot sleep {LOGGER_BOOT_DELAY_S} && {LOGGER_COMMAND}"
LOGGER_CHECK_DELAY_MS = 5000


def read_crontab():
    """Return the lines of the current user's crontab (empty list if none)."""
    result = subprocess.run(["crontab", "-l"], capture_output=True, text=True)
    return result.stdout.splitlines() if result.returncode == 0 else []


def write_crontab(lines):
    """Replace the current user's crontab with the given lines."""
    subprocess.run(["crontab", "-"], input="\n".join(lines) + "\n", text=True, check=True)


def logger_running():
    """True if a datalogger.py process is running."""
    return subprocess.run(["pgrep", "-f", "datalogger.py"], stdout=subprocess.DEVNULL).returncode == 0


class ControlPanel:
    def __init__(self, root):
        self.root = root
        self.root.title(f"Remora Control Panel ({UNIT_ID})")
        self.root.geometry("450x400")
        self.root.resizable(False, False)

        # Styles
        self.btn_font = ("Arial", 12, "bold")
        self.color_grey = "#d3d3d3"
        self.color_green = "#00ff00"
        self.color_red = "#ff0000"
        self.color_blue = "#4da6ff"

        # --- Action 1: Preview + Photo ---
        self.frame1 = tk.Frame(root, pady=10)
        self.frame1.pack(fill=tk.X)
        self.btn1 = tk.Button(self.frame1, text="Photo on desktop",
                              command=self.run_action_1,
                              font=self.btn_font, bg=self.color_grey,
                              width=18)
        self.btn1.pack(side=tk.LEFT, padx=15)
        self.led1 = tk.Label(self.frame1, text="●", font=("Arial", 40), fg=self.color_grey)
        self.led1.pack(side=tk.RIGHT, padx=5)

        # --- Action 2: Sensor Recording ---
        self.frame2 = tk.Frame(root, pady=10)
        self.frame2.pack(fill=tk.X)
        self.btn2 = tk.Button(self.frame2, text="Start sensors recording",
                              command=self.run_action_2,
                              font=self.btn_font, bg=self.color_grey,
                              width=18)
        self.btn2.pack(side=tk.LEFT, padx=15)
        self.led2 = tk.Label(self.frame2, text="●", font=("Arial", 40), fg=self.color_grey)
        self.led2.pack(side=tk.RIGHT, padx=5)

        # --- Action 3: Video scheduling ---
        self.frame3 = tk.Frame(root, pady=10)
        self.frame3.pack(fill=tk.X)
        self.btn3 = tk.Button(self.frame3, text="Start video recording\nnext min",
                              command=self.run_action_3,
                              font=self.btn_font, bg=self.color_grey,
                              width=18)
        self.btn3.pack(side=tk.LEFT, padx=15)
        self.led3 = tk.Label(self.frame3, text="●", font=("Arial", 40), fg=self.color_grey)
        self.led3.pack(side=tk.RIGHT, padx=5)

        # --- Action 4: Disable recording ---
        self.frame4 = tk.Frame(root, pady=10)
        self.frame4.pack(fill=tk.X)
        self.btn4 = tk.Button(self.frame4, text="Disable recording",
                              command=self.run_action_4,
                              font=self.btn_font, bg=self.color_blue,
                              width=18, fg="white")
        self.btn4.pack(side=tk.LEFT, padx=15)
        self.led4 = tk.Label(self.frame4, text="●", font=("Arial", 40), fg=self.color_grey)
        self.led4.pack(side=tk.RIGHT, padx=5)

        # --- Action 5: Reboot ---
        self.frame5 = tk.Frame(root, pady=10)
        self.frame5.pack(fill=tk.X)
        self.btn5 = tk.Button(self.frame5, text="Reboot Raspberry Pi",
                              command=self.run_action_5,
                              font=self.btn_font, bg="#ff6666",
                              fg="white", width=18)
        self.btn5.pack(side=tk.LEFT, padx=15)
        self.led5 = tk.Label(self.frame5, text="●", font=("Arial", 40), fg=self.color_grey)
        self.led5.pack(side=tk.RIGHT, padx=5)

        # Status bar
        self.status_label = tk.Label(root, text="Ready", bd=1, relief=tk.SUNKEN, anchor=tk.W)
        self.status_label.pack(side=tk.BOTTOM, fill=tk.X)


    def set_led(self, led, color):
        led.config(fg=color)

    def set_led_green(self, led):
        self.set_led(led, self.color_green)

    def update_status(self, message):
        self.status_label.config(text=message)

    # --- Action 1: Photo on desktop ---
    def run_action_1(self):
        self.update_status("Taking photo...")
        self.btn1.config(state="disabled")

        def task():
            try:
                now = datetime.now()
                filename = f"{UNIT_ID}_{now.strftime('%Y%m%d_%H%M%S')}.jpg"
                filepath = os.path.join(DESKTOP_PATH, filename)

                subprocess.run(
                    ["rpicam-still", "-o", filepath, "--timeout", "1000"],
                    check=True
                )

                self.root.after(0, lambda: self.set_led_green(self.led1))
                self.root.after(0, lambda: self.update_status(f"Saved: {filename}"))

            except Exception as e:
                # Keep the message: 'e' no longer exists when the callback runs
                msg = str(e)
                self.root.after(0, lambda: messagebox.showerror("Error", msg))
                self.root.after(0, lambda: self.set_led(self.led1, self.color_red))

            finally:
                self.root.after(0, lambda: self.btn1.config(state="normal"))

        threading.Thread(target=task, daemon=True).start()

    # --- Action 2: Sensor recording ---
    def run_action_2(self):
        """Start the logger now and restart it after every reboot."""
        self.update_status("Starting sensor recording...")
        self.btn2.config(state="disabled")

        try:
            # Restart the logger after a reboot or a power cut
            lines = [l for l in read_crontab() if LOGGER_COMMAND not in l]
            lines.insert(0, LOGGER_BOOT_ENTRY)
            write_crontab(lines)

            if logger_running():
                self.update_status("Sensor recording already running")
            else:
                subprocess.Popen(
                    LOGGER_COMMAND.split(),
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL
                )
                self.update_status("Sensor recording starting...")
                # The logger exits at once if a sensor does not answer: check
                # that it is still running a few seconds later.
                self.root.after(LOGGER_CHECK_DELAY_MS, self.check_logger)

            self.set_led_green(self.led2)

        except Exception as e:
            self.update_status("Sensor start failed")
            messagebox.showerror("Error", str(e))
            self.set_led(self.led2, self.color_red)

        finally:
            self.btn2.config(state="normal")

    def check_logger(self):
        if logger_running():
            self.update_status("Sensor recording active")
        else:
            self.set_led(self.led2, self.color_red)
            self.update_status("Sensor logger stopped")
            messagebox.showerror(
                "Error",
                "The sensor logger stopped right after starting.\n"
                "Check the sensors with 'i2cdetect -y 1' and run\n"
                f"{LOGGER_COMMAND} in a terminal to see the error.")

    # --- Action 3: Video scheduling ---
    def run_action_3(self):
        self.update_status("Scheduling video...")
        self.btn3.config(state="disabled")

        def task():
            try:
                now = datetime.now()
                next_minute = (now.minute + 1) % 60
                cron_entry = f"{next_minute} * * * * {VIDEO_COMMAND}"

                lines = [l for l in read_crontab() if VIDEO_COMMAND not in l]
                lines.insert(0, cron_entry)
                write_crontab(lines)

                self.root.after(0, lambda: self.set_led_green(self.led3))
                self.root.after(0, lambda: messagebox.showinfo("OK", "Video scheduled to next minute"))

            except Exception as e:
                msg = str(e)
                self.root.after(0, lambda: messagebox.showerror("Error", msg))
                self.root.after(0, lambda: self.set_led(self.led3, self.color_red))

            finally:
                self.root.after(0, lambda: self.btn3.config(state="normal"))

        threading.Thread(target=task, daemon=True).start()

    # --- Action 4: Disable recording ---
    def run_action_4(self):
        """Comment out the video and logger lines of the crontab.

        Recordings already running continue until the next reboot.
        """
        self.update_status("Disabling recording...")
        self.btn4.config(state="disabled")

        try:
            new_lines = []
            for l in read_crontab():
                if (VIDEO_COMMAND in l or LOGGER_COMMAND in l) and not l.startswith("#"):
                    new_lines.append("# " + l)
                else:
                    new_lines.append(l)
            write_crontab(new_lines)

            self.set_led_green(self.led4)
            self.update_status("Recording disabled from the next reboot")

        except Exception as e:
            messagebox.showerror("Error", str(e))
            self.set_led(self.led4, self.color_red)

        finally:
            self.btn4.config(state="normal")

    # --- Action 5: Reboot ---
    def run_action_5(self):
        if not messagebox.askyesno("Confirm", "Reboot Raspberry Pi?"):
            return

        subprocess.run(["sudo", "reboot"])


if __name__ == "__main__":
    root = tk.Tk()
    app = ControlPanel(root)
    root.mainloop()
