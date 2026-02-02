#!/bin/sh
#IMPORTANT: Keep line endings as LF! Otherwise container might fail to start!
set -e

pdm run isort . --profile black
pdm run black .