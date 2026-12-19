# Dropbox Camera Upload Processor
## Overview
Python scripts to process iPhone camera uploads into folders.

iPhones save files in the format: "YYYY-mm-dd HH.MM.ss.{jpg|jpeg|png|mov|mp4}", then Dropbox moves them to a folder called *Camera Uploads*.

This set of Python scripts does the following:
* **CameraUploadsConfig.py**: This file reads/creates a config file and then asks the user where the Dropbox Camera Uploads folder is.
* **CameraUploadsProcessor.py**: This file instantiates a **CameraUploadsConfig** and a **FileProcessor** and processes the Dropbox *Camera Uploads* directory.
* **CameraUploadsWatchdog.py**: This file instantiates a **CameraUploadsConfig** and a **FileProcessor** and watches the Dropbox  *Camera Uploads* directory for new files and processes them.
* **FileProcessor.py**: This file defines the workhorse class that processes files. It looks for files of the format YYYY-mm-dd HH.MM.ss.{jpg|jpeg|png|mov|mp4} and sorts them into folders by year and month.

To use these files, I recommend creating a shortcut to them and placing the shortcut in your startup directory.

## Setup
Requirements: Python 3 and its venv module (on Linux Mint: `sudo apt install python3-venv`).

Run any of the run scripts:
* `./run.sh` runs the processor, then the watchdog.
* `./run_processor.sh` runs the processor only.
* `./run_watchdog.sh` runs the watchdog only.

Each script cd's to its own folder and calls `setup_venv.sh`. That script creates `.venv` from `requirements.txt` when `.venv` is missing, broken, or missing packages. Do not copy or sync `.venv` between machines. Let each machine build its own.

The config file `CameraUploadsProcessor.ini` is kept on each machine outside Dropbox. By default it is in `%APPDATA%\CameraUploadsProcessor` on Windows, or `~/.config/CameraUploadsProcessor` on Linux and macOS. Set the `CONFIG_DIRECTORY` environment variable to use a different folder on a machine.

© 2021-2026 [Two Miles Solutions](https://www.twomilessolutions.com), All Rights Reserved.
