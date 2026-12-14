@echo off
rem Launch Claude Code for a Band seat with an Anthropic API key, without putting the key
rem in your user environment (where it would also switch your own Claude Code to API
rem billing). Band runs seats in bare mode, which reads no Claude login, only this key.
rem
rem   Key file: <home>\band-seats\anthropic-api-key.txt  (one line, the key only)
rem             override with SEAT_KEY_FILE
rem   Use:      band agent create ... --spawn-command <this file>
rem
rem The key file lives outside every repository. Never commit it.
setlocal

rem Band probes the runtime with --version in a stripped environment; that needs no key.
if /i "%~1"=="--version" goto run

set "KEYFILE=%SEAT_KEY_FILE%"
if not defined KEYFILE if defined USERPROFILE set "KEYFILE=%USERPROFILE%\band-seats\anthropic-api-key.txt"
rem Without USERPROFILE, assume the kit sits in the home folder: <home>\<kit>\scripts\.
if not defined KEYFILE for %%H in ("%~dp0..\..") do set "KEYFILE=%%~fH\band-seats\anthropic-api-key.txt"
if not exist "%KEYFILE%" (
  echo seat-claude: missing %KEYFILE% 1>&2
  exit /b 1
)
set /p ANTHROPIC_API_KEY=<"%KEYFILE%"

rem A seat launcher in scripts\seats\ names the seat, so its commits carry its own author.
rem (Band's --git-author-* flags apply only to Docker-hosted runtimes, not host-native ones.)
if defined SEAT_NAME (
  set "GIT_AUTHOR_NAME=%SEAT_NAME% (band seat)"
  set "GIT_AUTHOR_EMAIL=%SEAT_HANDLE%@seats.invalid"
  set "GIT_COMMITTER_NAME=%SEAT_NAME% (band seat)"
  set "GIT_COMMITTER_EMAIL=%SEAT_HANDLE%@seats.invalid"
)

:run
if defined APPDATA (
  call "%APPDATA%\npm\claude.cmd" %*
) else (
  for %%H in ("%~dp0..\..") do call "%%~fH\AppData\Roaming\npm\claude.cmd" %*
)
