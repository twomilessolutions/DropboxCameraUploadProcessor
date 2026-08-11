#!/bin/bash

#git pull

#chmod +x run.sh
source .venv/bin/activate
python3 CameraUploadsProcessor.py
python3 CameraUploadsWatchdog.py

#./run.sh