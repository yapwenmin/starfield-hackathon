@echo off
rem Launcher for the Lead seat: its git identity, then the shared key launcher.
set "SEAT_NAME=Lead"
set "SEAT_HANDLE=lead"
call "%~dp0..\seat-claude.cmd" %*
