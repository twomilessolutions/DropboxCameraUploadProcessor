#!/bin/bash

#git pull

#chmod +x run_watchdog.sh
cd "$(dirname "$0")" || exit 1
source ./setup_venv.sh
.venv/bin/python CameraUploadsWatchdog.py

#./run_watchdog.sh
