@echo off
setlocal EnableDelayedExpansion
REM Build a portable single-file MD Viewer.exe with PyInstaller (Windows V2 + AI/RAG)
REM Run this on Windows after installing Python 3.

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

echo Building MD Viewer.exe (this may take several minutes)...
%PYTHON% -m PyInstaller --noconfirm --clean --onefile --windowed ^
  --name "MD Viewer" ^
  --add-data "mdviewer.svg;." ^
  --add-data "mermaid.min.js;." ^
  --add-data "katex.min.js;." ^
  --hidden-import chat --hidden-import local --hidden-import rag ^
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
