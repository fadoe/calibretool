#!/usr/bin/env python3
import json
import os
import sys
import shutil
from typing import Optional

class CalibreConfigFile:
    def __init__(self, path: str):
        self.path = path
        self.data = self.load()

    def backup(self):
        if os.path.isfile(self.path):
            backup_path = self.path + ".bak"
            shutil.copy2(self.path, backup_path)
            print(f"Backup created: {backup_path}")

    def load(self):
        if not os.path.isfile(self.path):
            return {}
        try:
            with open(self.path, "r", encoding="utf-8") as f:
                return json.load(f)
        except json.JSONDecodeError as e:
            print(f"Warning: Could not decode JSON in {self.path}: {e}", file=sys.stderr)
            return {}
        except OSError as e:
            print(f"Warning: Could not read file {self.path}: {e}", file=sys.stderr)
            return {}

    def save(self):
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(self.data, f, indent=4, ensure_ascii=False)
            f.write("\n")

class GuiConfig(CalibreConfigFile):
    def apply(self):
        self.backup()
        self.data["dont_write_to_metadata"] = True
        self.save()
        print(f"Set dont_write_to_metadata = True in {self.path}.")

class ViewerConfig(CalibreConfigFile):
    def apply(self):
        self.backup()
        self.data["old_prefs_migrated"] = True
        self.data.setdefault("session_data", {})
        self.data["session_data"].setdefault("standalone_misc_settings", {})
        self.data["session_data"]["standalone_misc_settings"]["save_annotations_ebook"] = False
        self.save()
        print(f"Set save_annotations_ebook = False in {self.path}.")

def get_calibre_config_dir() -> Optional[str]:
    home = os.path.expanduser("~")
    linux_path = os.path.join(home, ".config", "calibre")
    mac_path = os.path.join(home, "Library", "Preferences", "calibre")
    if os.path.isdir(linux_path):
        return linux_path
    if os.path.isdir(mac_path):
        return mac_path
    return None

def print_help():
    print("""
CalibreTool - Calibre configuration utility

Usage:
  python3 main.py config:disable-metadata-write
      Apply configuration to prevent writing metadata and annotations into e-book files.

  python3 main.py config:disable-metadata-write --gui-only
      Apply configuration only for the Calibre GUI (metadata protection).

  python3 main.py config:disable-metadata-write --viewer-only
      Apply configuration only for the Calibre Viewer (annotation protection).

  python3 main.py
      Show this help message.
""")

def main():
    if len(sys.argv) >= 2 and sys.argv[1] == "config:disable-metadata-write":
        config_dir = get_calibre_config_dir()
        if not config_dir:
            print("Calibre configuration directory not found.", file=sys.stderr)
            sys.exit(1)
        gui_cfg = GuiConfig(os.path.join(config_dir, "gui.json"))
        viewer_cfg = ViewerConfig(os.path.join(config_dir, "viewer-webengine.json"))
        if len(sys.argv) == 2:
            gui_cfg.apply()
            viewer_cfg.apply()
        elif len(sys.argv) == 3 and sys.argv[2] == "--gui-only":
            gui_cfg.apply()
        elif len(sys.argv) == 3 and sys.argv[2] == "--viewer-only":
            viewer_cfg.apply()
        else:
            print_help()
    else:
        print_help()

if __name__ == "__main__":
    main()
