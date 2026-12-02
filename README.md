# ModeSwitch

One-click "modes" for my PC. Pick a mode (Code, Study, Relax, ...) and it launches everything that goes with it: Chrome in the right profiles with the right tabs, plus apps like Discord.

## Why

My work, study, and hobby stuff lives in different Chrome profiles. Opening each one by hand and loading the right tabs every day got old, so this does it in one command.

## Status

Early prototype. Right now it's a script (`scratch.py`) that opens multiple Chrome profiles, each with its own URLs. The rest of the app is being built step by step.

## Requirements

- Windows
- Python 3.10+
- Google Chrome
- No third-party packages

## Setup

```
git clone https://github.com/<your-username>/modeswitch-app.git
cd modeswitch-app
py -m venv .venv
.venv\Scripts\activate
```

## Usage (current prototype)

1. In each Chrome profile, open `chrome://version` and read the last part of **Profile Path** (e.g. `Default`, `Profile 3`). That's the folder name.
2. Edit the profile-to-URLs dict in `scratch.py`.
3. Run `python scratch.py`.

## Roadmap

- [x] Launch multiple Chrome profiles from one script
- [ ] Auto-detect profile names from Chrome's `Local State`
- [ ] Handlers for apps and URI schemes (Discord, Genshin)
- [ ] Modes defined in `modes.json`
- [ ] tkinter UI with one button per mode
- [ ] Error handling and staggered launches
- [ ] Package as an `.exe` with PyInstaller

## Tech

Python standard library only: `subprocess`, `os`, `json`, `tkinter`.