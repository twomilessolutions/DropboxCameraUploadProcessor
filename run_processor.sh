#!/bin/bash

#git pull

#chmod +x run_processor.sh
cd "$(dirname "$0")" || exit 1
source ./setup_venv.sh
.venv/bin/python CameraUploadsProcessor.py

#./run_processor.sh
