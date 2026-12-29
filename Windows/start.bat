@echo off
setlocal
REM Launch MD Viewer (Windows V2 + AI / RAG / local AI)

set "SCRIPT_DIR=%~dp0"
cd /d "%SCRIPT_DIR%"

where py >nul 2>&1
if %ERRORLEVEL% equ 0 (
  set "PYTHON=py -3"
) else (
  where python >nul 2>&1
  if %ERRORLEVEL% equ 0 (
    set "PYTHON=python"
  ) else (
    echo Python was not found. Install Python 3 from https://www.python.org/downloads/
    echo Make sure "Add Python to PATH" is checked during installation.
    pause
    exit /b 1
  )
)

REM Ensure core dependencies
%PYTHON% -c "import PySide6, markdown_it, pygments, mdit_py_plugins" >nul 2>&1
if %ERRORLEVEL% neq 0 (
  echo Installing dependencies from requirements-windows.txt ...
  %PYTHON% -m pip install -r "%SCRIPT_DIR%requirements-windows.txt"
  if %ERRORLEVEL% neq 0 (
    echo Failed to install packages.
    pause
    exit /b 1
  )
)

%PYTHON% "%SCRIPT_DIR%mdviewer.py" %*
endlocal
