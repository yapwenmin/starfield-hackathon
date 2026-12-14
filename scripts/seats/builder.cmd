@echo off
rem Launcher for the Builder seat: its git identity, then the shared key launcher.
set "SEAT_NAME=Builder"
set "SEAT_HANDLE=builder"
call "%~dp0..\seat-claude.cmd" %*
