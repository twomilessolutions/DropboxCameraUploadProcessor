#!/bin/bash

#git pull

#chmod +x run.sh
cd "$(dirname "$0")" || exit 1
source ./setup_venv.sh
.venv/bin/python CameraUploadsProcessor.py
.venv/bin/python CameraUploadsWatchdog.py

#./run.sh
