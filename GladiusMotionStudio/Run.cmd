@echo off
setlocal DisableDelayedExpansion
chcp 65001 >nul
set "PYTHONUTF8=1"
set "GMS_PY="
if defined GLADIUS_PYTHON set "GMS_PY=%GLADIUS_PYTHON%"
if not defined GLADIUS_BLENDER if exist "%LOCALAPPDATA%\GladiusMotionStudio\blender.txt" set /p "GLADIUS_BLENDER="<"%LOCALAPPDATA%\GladiusMotionStudio\blender.txt"
if defined GLADIUS_BLENDER if exist "%GLADIUS_BLENDER%\blender.exe" set "GLADIUS_BLENDER=%GLADIUS_BLENDER%\blender.exe"
if defined GLADIUS_BLENDER if not exist "%GLADIUS_BLENDER%" set "GLADIUS_BLENDER="
if not defined GLADIUS_BLENDER for /f "delims=" %%D in ('dir /b /ad /o-n "%ProgramFiles%\Blender Foundation\Blender *" 2^>nul') do if not defined GLADIUS_BLENDER if exist "%ProgramFiles%\Blender Foundation\%%D\blender.exe" set "GLADIUS_BLENDER=%ProgramFiles%\Blender Foundation\%%D\blender.exe"
if not defined GLADIUS_BLENDER for /f "delims=" %%D in ('where blender.exe 2^>nul') do if not defined GLADIUS_BLENDER set "GLADIUS_BLENDER=%%D"
if defined GLADIUS_BLENDER for %%D in ("%GLADIUS_BLENDER%") do for /d %%V in ("%%~dpD*.*") do if not defined GMS_PY if exist "%%~fV\python\bin\python.exe" set "GMS_PY=%%~fV\python\bin\python.exe"
if defined GMS_PY goto run
where py.exe >nul 2>nul
if errorlevel 1 goto python
py -3 %*
exit /b %errorlevel%
:python
set "GMS_PY=python"
:run
"%GMS_PY%" %*
exit /b %errorlevel%
