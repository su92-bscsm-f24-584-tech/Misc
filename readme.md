# Miscellaneous Utilities

A collection of small utilities, automation scripts, shell tools, command-line experiments, and system-level projects that do not belong to a single specific project category.

This directory contains practical tools built around operating-system automation, shell scripting, media processing, and command-line workflows.

---

## Contents

### 🔊 Audio & Media Automation

Utilities for:

- Audio scheduling
- Automated media playback
- Audio file selection
- Scheduled tasks
- Multimedia processing

### 🐚 Shell & Command-Line Tools

Scripts and utilities built using:

- Bash
- Shell scripting
- Linux command-line tools
- Windows command-line tools
- Git Bash

### ⚙️ System Automation

Small tools designed to automate repetitive operating-system tasks and workflows.

---

## Projects

### Windows Audio Scheduler

A lightweight Bash-based automation utility designed specifically for Windows through Git Bash.

The utility allows users to:

- Scan local folders for audio files
- Select a preferred audio track
- Save the selected track
- Configure a daily playback time
- Create a Windows Task Scheduler task
- Play audio automatically in the background

#### Supported Audio Formats

- `.mp3`
- `.wav`
- `.m4a`
- `.wma`

#### Technologies

- Bash
- Git Bash
- Windows Task Scheduler
- `schtasks`
- CLI media players

Supported media players may include:

- `mpv`
- `vlc`
- `ffplay`

---

## Example Project Structure

```text
Misc/
├── Audio-Scheduler/
│   ├── audio_config.sh
│   ├── cron_player.sh
│   ├── selected.txt
│   └── README.md
│
└── Other Utilities/
    ├── shell scripts
    ├── command-line tools
    └── system automation utilities
