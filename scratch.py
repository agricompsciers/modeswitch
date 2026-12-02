import subprocess
import time

CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

work = {
    "Default": [
        "https://claude.ai/new",
        "https://github.com/agricompsciers",
        "https://gemini.google.com/"

    ],
    "Profile 3": [
        "https://web.whatsapp.com/",
        "https://class.ipb.ac.id/",
    ] 
}

for profile, urls in work.items():
    command = [
        CHROME_PATH,
        f"--profile-directory={profile}",
        "--new-window",
        *urls
    ]

    subprocess.Popen(command)

    time.sleep(1)