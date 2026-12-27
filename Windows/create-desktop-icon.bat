@echo off
setlocal
REM Create a desktop shortcut for MD Viewer

set "SCRIPT_DIR=%~dp0"
set "PROJECT_ROOT=%SCRIPT_DIR%.."
set "TARGET=%SCRIPT_DIR%start.bat"
set "ICON=%PROJECT_ROOT%\mdviewer.svg"
set "DESKTOP=%USERPROFILE%\Desktop"
set "LNK=%DESKTOP%\MD Viewer.lnk"

if not exist "%TARGET%" (
  echo start.bat not found.
  pause
  exit /b 1
)

powershell -NoProfile -Command ^
  "$ws = New-Object -ComObject WScript.Shell; " ^
  "$s = $ws.CreateShortcut('%LNK%'); " ^
  "$s.TargetPath = '%TARGET%'; " ^
  "$s.WorkingDirectory = '%SCRIPT_DIR%'; " ^
  "$s.Description = 'MD Viewer - Markdown reader'; " ^
  "$s.Save()"

echo Desktop shortcut created: %LNK%
echo Note: SVG icons may not display on the shortcut; replace with a .ico if needed.
pause
endlocal
