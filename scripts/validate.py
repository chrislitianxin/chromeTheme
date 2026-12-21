#!/usr/bin/env python3
"""Check each theme's manifest.json against the keys Chrome accepts.

Key lists mirror chrome/browser/themes/browser_theme_pack.cc in Chromium.
A misspelled key is silently ignored by Chrome, so catch it here.
Usage: scripts/validate.py [theme_dir ...]   (defaults to every theme)
"""
import json
import pathlib
import re
import sys

IMAGES = {
    "theme_frame", "theme_frame_inactive", "theme_frame_incognito",
    "theme_frame_incognito_inactive", "theme_toolbar", "theme_tab_background",
    "theme_tab_background_inactive", "theme_tab_background_incognito",
    "theme_tab_background_incognito_inactive", "theme_ntp_background",
    "theme_frame_overlay", "theme_frame_overlay_inactive",
    "theme_button_background", "theme_ntp_attribution",
    "theme_window_control_background",
}
COLORS = {
    "background_tab", "background_tab_inactive", "background_tab_incognito",
    "background_tab_incognito_inactive", "bookmark_text", "button_background",
    "frame", "frame_inactive", "frame_incognito", "frame_incognito_inactive",
    "ntp_background", "ntp_header", "ntp_link", "ntp_text",
    "omnibox_background", "omnibox_text", "tab_background_text",
    "tab_background_text_inactive", "tab_background_text_incognito",
    "tab_background_text_incognito_inactive", "tab_text", "toolbar",
    "toolbar_button_icon", "toolbar_text",
}
TINTS = {"background_tab", "buttons", "frame", "frame_inactive",
         "frame_incognito", "frame_incognito_inactive"}
PROPERTIES = {"ntp_background_alignment", "ntp_background_repeat",
              "ntp_logo_alternate"}
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def validate(theme_dir: pathlib.Path) -> list[str]:
    errors = []
    manifest = json.loads((theme_dir / "manifest.json").read_text())
    if manifest.get("manifest_version") != 3:
        errors.append("manifest_version must be 3")
    for field in ("name", "version", "theme"):
        if field not in manifest:
            errors.append(f"missing '{field}'")
    version = manifest.get("version")
    if "version" in manifest and not (
            isinstance(version, str) and re.fullmatch(r"\d+(\.\d+){0,3}", version)):
        errors.append("version must be 1-4 dot-separated integers")
    if len(manifest.get("description", "")) > 132:
        errors.append("description is longer than 132 characters")
    theme = manifest.get("theme", {})
    for section in theme:
        if section not in ("images", "colors", "tints", "properties"):
            errors.append(f"unknown theme section '{section}' (Chrome ignores it)")
    for section, allowed in (("images", IMAGES), ("colors", COLORS),
                             ("tints", TINTS), ("properties", PROPERTIES)):
        for key in theme.get(section, {}):
            if key not in allowed:
                errors.append(f"unknown {section} key '{key}' (Chrome ignores it)")
    for key, value in theme.get("colors", {}).items():
        rgb_ok = (isinstance(value, list) and len(value) in (3, 4)
                  and all(isinstance(c, int) and 0 <= c <= 255 for c in value[:3]))
        alpha_ok = rgb_ok and (
            len(value) == 3
            or (isinstance(value[3], (int, float)) and not isinstance(value[3], bool)
                and 0 <= value[3] <= 1))
        if not (rgb_ok and alpha_ok):
            errors.append(f"color '{key}' must be [r, g, b] or [r, g, b, alpha 0-1]")
    for key, rel in theme.get("images", {}).items():
        paths = rel.values() if isinstance(rel, dict) else [rel]
        for p in paths:
            f = theme_dir / p
            if not p.startswith("images/"):
                errors.append(f"image '{key}' -> {p} is outside images/, so package.sh leaves it out")
            elif not f.is_file():
                errors.append(f"image '{key}' -> {p} does not exist")
            elif f.read_bytes()[:8] != PNG_MAGIC:
                errors.append(f"image '{key}' -> {p} is not a PNG file")
    return errors


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent.parent
    dirs = [pathlib.Path(a) for a in sys.argv[1:]] or sorted(
        p.parent for p in root.glob("*/manifest.json"))
    failed = False
    for d in dirs:
        errors = validate(d)
        print(f"{d.name}: {'ok' if not errors else 'FAILED'}")
        for e in errors:
            print(f"  - {e}")
        failed |= bool(errors)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
