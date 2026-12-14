@echo off
rem Launcher for the Optimizer seat: its git identity, then the shared key launcher.
set "SEAT_NAME=Optimizer"
set "SEAT_HANDLE=optimizer"
call "%~dp0..\seat-claude.cmd" %*
