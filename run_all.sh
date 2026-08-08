#!/bin/bash

#git pull

#chmod +x run_all.sh
source .venv/bin/activate
python3 CameraUploadsProcessor.py
python3 CameraUploadsWatchdog.py

#./run_all.sh