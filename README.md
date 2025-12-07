# CalibreTool

This Python script automates the configuration of Calibre to prevent overwriting metadata and saving annotations directly into e-book files.

## How it works

The script sets two important options in Calibre's configuration files:

1. **Metadata Protection (`gui.json`):**
   - In the file `gui.json`, the value `dont_write_to_metadata` is set to `true`.
   - This ensures that changes to metadata (such as title, author, etc.) in Calibre are **no longer written into the e-book files themselves**, but are only stored in Calibre's database.

2. **Annotation Protection (`viewer-webengine.json`):**
   - In the file `viewer-webengine.json`, under `session_data -> standalone_misc_settings`, the value `save_annotations_ebook` is set to `false`.
   - This ensures that annotations created in the Calibre Viewer are **no longer saved into the e-book files**.

## Usage

The script automatically detects the Calibre configuration directory (supports Linux and macOS) and applies the changes. Existing settings are overwritten or added as needed.

### Running the script

```bash
python3 main.py
```

After execution, confirmation messages will appear indicating that the settings have been applied.

## Notes
- The changes only affect the local Calibre installation of the current user.
- After running the script, metadata and annotation changes will **no longer be written into the e-book files**.
- Metadata within Calibre itself remains up to date and is displayed as usual.

## Advantages
- Protects original files from unwanted changes.
- Ideal for users who want to archive e-books or synchronize them with other programs.

## Compatibility
- Tested on Linux and macOS with Calibre.
- For Windows, the configuration directory may need to be adjusted.

---

**Note:**
This script modifies Calibre configuration files. It is recommended to back up these files if you have custom settings you wish to preserve.
