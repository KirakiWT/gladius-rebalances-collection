@echo off
setlocal
call "%~dp0Run.cmd" "%~dp0install_maps.py"
if errorlevel 1 echo Installation failed. See README.md
pause
