@echo off
setlocal DisableDelayedExpansion
set "B=%~1"
if not defined B set /p "B=Drop blender.exe or its folder here, then press Enter: "
set "B=%B:"=%"
if exist "%B%\blender.exe" set "B=%B%\blender.exe"
if not exist "%B%" goto fail
for %%F in ("%B%") do if /i not "%%~nxF"=="blender.exe" goto fail
for %%F in ("%B%") do set "BD=%%~dpF"
if not exist "%LOCALAPPDATA%\GladiusMotionStudio" mkdir "%LOCALAPPDATA%\GladiusMotionStudio"
chcp 65001 >nul
> "%LOCALAPPDATA%\GladiusMotionStudio\blender.txt" <nul set /p "=%B%"
call "%~dp0Start.cmd"
exit /b %errorlevel%
:fail
echo Choose blender.exe
pause
exit /b 1
