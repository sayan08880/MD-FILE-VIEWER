# MD Viewer

## Install
```bash
cd ~/Downloads
unzip mdviewer-installer.zip
cd mdviewer-installer
bash install.sh
```

## Run
- Open **MD Viewer** from your app menu, or double-click any `.md` file.
- From a terminal:
```bash
python ~/.Apps/mdviewer/mdviewer.py
python ~/.Apps/mdviewer/mdviewer.py notes.md
```

## Reinstall or update
Close the app, then:
```bash
cd ~/Downloads/mdviewer-installer
bash install.sh
```

## Clean reinstall
```bash
cd ~/Downloads/mdviewer-installer
bash uninstall.sh
bash install.sh
```

## Where things go
- App files: `~/.Apps/mdviewer/`
- Menu entry: `~/.local/share/applications/mdviewer.desktop` (Linux needs it there)

## Problems
- **pacman cannot find or download a package:** run `sudo pacman -Syu`, then `bash install.sh` again.
- **App does not open:** run it from a terminal (see Run) and read the error.
