"""Generate QGIS plugins.xml for GitHub Pages. Set PAGES_BASE_URL to your actual Pages site URL."""
import os
from pathlib import Path
from urllib.parse import quote
import configparser
import zipfile
import xml.etree.ElementTree as ET

BASE = Path(__file__).resolve().parent
URL = os.environ.get("PAGES_BASE_URL", "").rstrip("/")
if not URL.startswith("https://"):
    raise SystemExit("Set PAGES_BASE_URL to the HTTPS URL of your GitHub Pages site")
root = ET.Element("plugins")
seen = set()
for archive in sorted((BASE / "plugins").glob("*.zip")):
    with zipfile.ZipFile(archive) as z:
        names = [n for n in z.namelist() if n.count("/") == 1 and n.endswith("/metadata.txt")]
        if len(names) != 1:
            raise ValueError(f"Invalid plugin archive: {archive.name}")
        cfg = configparser.ConfigParser(interpolation=None)
        cfg.read_string(z.read(names[0]).decode("utf-8-sig"))
        meta = cfg["general"]
        plugin_id = names[0].split("/")[0]
        version = meta.get("version", "0.0.0")
        if plugin_id in seen:
            raise ValueError(f"Multiple ZIP versions for {plugin_id}: publish only latest")
        seen.add(plugin_id)
        entry = ET.SubElement(root, "pyqgis_plugin", {"name": meta.get("name", plugin_id), "version": version, "plugin_id": plugin_id})
        fields = {
            "description": meta.get("description", ""), "about": meta.get("about", ""),
            "version": version, "qgis_minimum_version": meta.get("qgisMinimumVersion", "3.22"),
            "author_name": meta.get("author", ""), "file_name": archive.name,
            "download_url": URL + "/plugins/" + quote(archive.name),
            "homepage": URL, "experimental": "False", "deprecated": "False"
        }
        for tag, value in fields.items():
            ET.SubElement(entry, tag).text = value
ET.indent(root, space="  ")
ET.ElementTree(root).write(BASE / "plugins.xml", encoding="utf-8", xml_declaration=True)
print(f"Generated plugins.xml for {len(seen)} plugin(s)")
