#!/usr/bin/env python3
import json
import os
import sys
import shutil

def calibre_config_path():
    home = os.path.expanduser("~")
    # Linux
    linux_path = os.path.join(home, ".config", "calibre")
    # macOS
    mac_path = os.path.join(home, "Library", "Preferences", "calibre")

    if os.path.isdir(linux_path):
        return linux_path
    if os.path.isdir(mac_path):
        return mac_path

    print("Calibre configuration directory not found.", file=sys.stderr)
    sys.exit(1)

def load_json(path):
    if not os.path.isfile(path):
        return {}
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}

def save_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
        f.write("\n")

def backup_file(path):
    if os.path.isfile(path):
        backup_path = path + ".bak"
        shutil.copy2(path, backup_path)
        print(f"Backup created: {backup_path}")

def apply_gui_config(cfg_dir):
    gui_cfg = os.path.join(cfg_dir, "gui.json")
    backup_file(gui_cfg)
    gui = load_json(gui_cfg)
    gui["dont_write_to_metadata"] = True
    save_json(gui_cfg, gui)
    print(f"Set dont_write_to_metadata = True in {gui_cfg}.")

def apply_viewer_config(cfg_dir):
    viewer_cfg = os.path.join(cfg_dir, "viewer-webengine.json")
    backup_file(viewer_cfg)
    viewer = load_json(viewer_cfg)
    viewer["old_prefs_migrated"] = True
    viewer.setdefault("session_data", {})
    viewer["session_data"].setdefault("standalone_misc_settings", {})
    viewer["session_data"]["standalone_misc_settings"]["save_annotations_ebook"] = False
    save_json(viewer_cfg, viewer)
    print(f"Set save_annotations_ebook = False in {viewer_cfg}.")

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

if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "config:disable-metadata-write":
        cfg_dir = calibre_config_path()
        if len(sys.argv) == 2:
            apply_gui_config(cfg_dir)
            apply_viewer_config(cfg_dir)
        elif len(sys.argv) == 3 and sys.argv[2] == "--gui-only":
            apply_gui_config(cfg_dir)
        elif len(sys.argv) == 3 and sys.argv[2] == "--viewer-only":
            apply_viewer_config(cfg_dir)
        else:
            print_help()
    else:
        print_help()
