# NexTech Desktop

![Windows build](https://github.com/Petrocelli900/nextech-desktop/actions/workflows/build.yml/badge.svg)

Read-only system dashboard for Windows. Displays system identity, architecture and disk capacity; exports a local JSON report on request. No administrator privileges or network access required.

## Download
[Preview releases](https://github.com/Petrocelli900/nextech-desktop/releases) — unsigned executable, available after a successful build. Windows may display a SmartScreen warning. Review the source before running.

## Run from source
Python 3.12 with Tkinter: `python app.py`.

## Tests
`python -m unittest discover -v` tests the snapshot logic. GUI interaction still requires manual testing on Windows.

## Status
Experimental preview (0.1.0). Does not monitor CPU/GPU or modify system settings. Do not publish exported reports without reviewing computer identifiers.