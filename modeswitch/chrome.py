import subprocess
import time
import json
import os

CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

script_dir = script_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
json_path = os.path.join(script_dir, "modes.json")

with open(json_path, "r") as f:
    modes = json.load(f)

def launch_chrome_work(modes):
    work_mode = modes["work"]["chrome"]

    for profile, urls in work_mode.items():
        command = [
            CHROME_PATH,
            f"--profile-directory={profile}",
            "--new-window",
            *urls
        ]
        subprocess.Popen(command)
        time.sleep(1)

def launch_chrome_relax(modes):
    relax_mode = modes["relax"]["chrome"]

    for profile, urls in relax_mode.items():
        command = [
            CHROME_PATH,
            f"--profile-directory={profile}",
            "--new-window",
            *urls
        ]
        subprocess.Popen(command)
        time.sleep(1)