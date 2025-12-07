# CalibreTool

This Python tool automates the configuration of Calibre to prevent overwriting metadata and saving annotations directly into e-book files. It is designed for use on Linux and macOS systems.

## Features
- Prevents Calibre from writing metadata changes into e-book files (GUI configuration)
- Prevents Calibre Viewer from saving annotations into e-book files (Viewer configuration)
- Creates backup files before modifying configuration
- Supports selective configuration via command-line arguments
- Uses a Python virtual environment if available

## Usage

### With the shell script
Make sure the shell script `calibretool` is executable:

```sh
chmod +x calibretool
```

Run the tool with one of the following commands:

```sh
./calibretool config:disable-metadata-write
```
*Sets both GUI and Viewer configuration.*

```sh
./calibretool config:disable-metadata-write --gui-only
```
*Sets only the GUI configuration (metadata protection).*

```sh
./calibretool config:disable-metadata-write --viewer-only
```
*Sets only the Viewer configuration (annotation protection).*

If called without arguments, a help message is displayed.

### Directly with Python

Activate the virtual environment (recommended):

```sh
source venv/bin/activate
```

Run the script:

```sh
python main.py config:disable-metadata-write
python main.py config:disable-metadata-write --gui-only
python main.py config:disable-metadata-write --viewer-only
```

## How it works
- The tool locates the Calibre configuration directory (`~/.config/calibre` on Linux, `~/Library/Preferences/calibre` on macOS).
- It updates `gui.json` to set `dont_write_to_metadata: true` (prevents metadata changes in e-books).
- It updates `viewer-webengine.json` to set `save_annotations_ebook: false` (prevents annotation changes in e-books).
- Before any change, a backup of the original configuration file is created with the `.bak` extension.
- The code is structured using object-oriented principles for maintainability and extensibility.

## Compatibility
- Linux and macOS (Windows support would require path adjustments)
- Python 3.7+

## Notes
- Only the current user's Calibre configuration is affected.
- Backups are created automatically before any change.
- If configuration files are missing or corrupted, warnings are shown and new files are created as needed.

## Example output
```
Backup created: /home/falk/.config/calibre/gui.json.bak
Set dont_write_to_metadata = True in /home/falk/.config/calibre/gui.json.
Backup created: /home/falk/.config/calibre/viewer-webengine.json.bak
Set save_annotations_ebook = False in /home/falk/.config/calibre/viewer-webengine.json.
```

---

**Warning:**
This tool modifies Calibre configuration files. Make sure to keep backups if you have custom settings you wish to preserve.
