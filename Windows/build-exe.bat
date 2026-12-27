@echo off
setlocal EnableDelayedExpansion
REM Build a portable single-file MD Viewer.exe with PyInstaller
REM Run this on Windows after installing Python.

set "SCRIPT_DIR=%~dp0"
cd /d "%SCRIPT_DIR%"

where py >nul 2>&1
if %ERRORLEVEL% equ 0 (
  set "PYTHON=py -3"
) else (
  set "PYTHON=python"
)

echo Installing build dependencies...
%PYTHON% -m pip install -r requirements-windows.txt
if %ERRORLEVEL% neq 0 goto :error

echo Building MD Viewer.exe (this may take a few minutes)...
%PYTHON% -m PyInstaller --noconfirm --clean --onefile --windowed ^
  --name "MD Viewer" ^
  --icon "%SCRIPT_DIR%..\mdviewer.svg" ^
  --add-data "mdviewer.py;." ^
  mdviewer.py

if %ERRORLEVEL% neq 0 goto :error

echo.
echo Build finished.
echo EXE location: %SCRIPT_DIR%dist\MD Viewer.exe
echo You can copy that file anywhere and run it without Python.
goto :eof

:error
echo Build failed.
pause
exit /b 1
