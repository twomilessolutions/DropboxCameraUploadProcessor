#!/bin/bash
# Ensures ./.venv exists and has the packages from requirements.txt.
# A .venv is tied to one machine and OS, so rebuild it when it is missing,
# broken, or incomplete. Source this file from a run script after cd'ing here.

if ! .venv/bin/python -c "import colorama, watchdog" >/dev/null 2>&1; then
    echo "Setting up virtual environment..."
    rm -rf .venv
    if ! python3 -m venv .venv; then
        echo "Could not create .venv. On Debian/Ubuntu run: sudo apt install python3-venv" >&2
        exit 1
    fi
    if ! .venv/bin/python -m pip install --quiet -r requirements.txt; then
        echo "Could not install packages from requirements.txt" >&2
        exit 1
    fi
fi
