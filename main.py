#!/usr/bin/env python3
import json
import os
import sys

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

def apply_settings():
    cfg_dir = calibre_config_path()
    # Block writing metadata in Calibre GUI
    gui_cfg = os.path.join(cfg_dir, "gui.json")
    gui = load_json(gui_cfg)
    gui["dont_write_to_metadata"] = True
    save_json(gui_cfg, gui)
    print(f"Set dont_write_to_metadata = True in {gui_cfg}.")

    # Block saving annotations in Calibre Viewer
    viewer_cfg = os.path.join(cfg_dir, "viewer-webengine.json")
    viewer = load_json(viewer_cfg)
    viewer["old_prefs_migrated"] = True
    viewer.setdefault("session_data", {})
    viewer["session_data"].setdefault("standalone_misc_settings", {})
    viewer["session_data"]["standalone_misc_settings"]["save_annotations_ebook"] = False
    save_json(viewer_cfg, viewer)
    print(f"Set save_annotations_ebook = False in {viewer_cfg}.")

if __name__ == "__main__":
    apply_settings()
