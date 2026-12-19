@echo off
setlocal
call "%~dp0Run.cmd" "%~dp0build.py" --package
if errorlevel 1 (
  pause
  exit /b 1
)
echo Portable application and ZIP built.
pause
