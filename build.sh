#!/bin/bash

pip install --break-system-packages "hatchling<1.22"
rm -rf dist/
python -m build

hatch publish --user __token__ --no-prompt --auth $PYKEY

