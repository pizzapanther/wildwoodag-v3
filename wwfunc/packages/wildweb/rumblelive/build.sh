#!/bin/bash

set -e

# DigitalOcean needs virtualenv/bin/activate_this.py, which `python -m venv`
# does not create. The Python version must match the runtime in project.yml.
uv venv --clear --no-project --python 3.11 virtualenv
uv pip install --python virtualenv/bin/python -r requirements.txt
