@echo off
rem Launcher for the Checker seat: its git identity, then the shared key launcher.
set "SEAT_NAME=Checker"
set "SEAT_HANDLE=checker"
call "%~dp0..\seat-claude.cmd" %*
