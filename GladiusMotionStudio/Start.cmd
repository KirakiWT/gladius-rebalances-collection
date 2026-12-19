@echo off
setlocal
call "%~dp0Run.cmd" "%~dp0MotionStudio.pyz" %*
if errorlevel 1 (
  if "%~1"=="" pause
  exit /b 1
)
