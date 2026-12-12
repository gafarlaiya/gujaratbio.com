@echo off
rem Starts the GBO Tally helper in the background. Keep this file next to gbo-tally-helper.ps1 and tally-key.txt.
rem To start it with Windows: press Windows+R, type shell:startup, and put a shortcut to this file in that folder.
start "" powershell.exe -NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File "%~dp0gbo-tally-helper.ps1"
