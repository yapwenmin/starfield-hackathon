@echo off
rem Run the event harness in WSL from Windows. Pass absolute paths (C:\... is fine).
rem   scripts\harness.cmd run --track toy --repo C:\Users\me\band-work\toy-result --stage 1 --out C:\Users\me\band-work\checks\toy-s1
wsl -d Ubuntu --cd "%~dp0" -e bash ./harness.sh %*
