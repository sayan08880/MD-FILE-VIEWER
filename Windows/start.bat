@echo off
setlocal EnableDelayedExpansion
REM MD Viewer - Windows launcher
REM Runs the Python source. For a portable EXE use the GitHub Actions build.

set "SCRIPT_DIR=%~dp0"
set "PROJECT_ROOT=%SCRIPT_DIR%.."
set "SRC=%PROJECT_ROOT%\mdviewer.py"
if not exist "%SRC%" set "SRC=%SCRIPT_DIR%mdviewer.py"

where py >nul 2>&1
if %ERRORLEVEL% equ 0 (
  set "PYTHON=py -3"
) else (
  where python >nul 2>&1
  if %ERRORLEVEL% equ 0 (
    set "PYTHON=python"
  ) else (
    echo Python was not found. Install Python 3 from https://www.python.org/downloads/
    echo Make sure "Add Python to PATH" is checked.
    pause
    exit /b 1
  )
)

REM Ensure dependencies
%PYTHON% -c "import PySide6, markdown_it, pygments" >nul 2>&1
if %ERRORLEVEL% neq 0 (
  echo Installing dependencies...
  %PYTHON% -m pip install -r "%SCRIPT_DIR%requirements-windows.txt"
  if %ERRORLEVEL% neq 0 (
    echo Failed to install packages.
    pause
    exit /b 1
  )
)

%PYTHON% "%SRC%" %*
endlocal
