# img2plotter-svg

Lightweight Python CLI to clean up SVG files for **vinyl plotters** and **3D-printed inlays**.  
*Schlankes Python-CLI-Tool, um SVG-Dateien für **Schneideplotter** und **3D-Druck-Inlays** zu bereinigen.*

---

## English

### Why this tool?
Automatic vectorizers often produce duplicate lines, empty paths, or open contours. This causes vinyl plotters to cut the same line twice or slicers/CAD tools to fail during extrusion.

### Features
- Removes duplicate `<path>` elements (prevents double cuts)
- Removes empty paths
- Optional `--close-paths` flag to close open contours for 3D-printed inlays

### Usage
Requires Python 3 only (no external libraries needed).

```bash
python3 clean_svg.py my_logo.svg
```

Close open paths automatically and specify a custom output filename:

```bash
python3 clean_svg.py my_logo.svg -o logo_ready.svg --close-paths
```

---

## Deutsch

### Warum dieses Tool?
Automatische Vektorisierer erzeugen oft doppelte Linien, leere Pfade oder offene Konturen. Das führt dazu, dass Plotter zweimal über dieselbe Stelle schneiden oder Slicer/CAD-Tools beim Extrudieren Fehler werfen.

### Features
- Entfernt doppelte `<path>`-Elemente (verhindert Doppelschnitte)
- Entfernt leere Pfade
- Option `--close-paths` zum Schließen offener Pfade für 3D-Druck-Inlays

### Nutzung
Benötigt nur Python 3 (keine externen Bibliotheken nötig).

```bash
python3 clean_svg.py mein_logo.svg
```

Mit automatischem Schließen offener Pfade und eigenem Dateinamen:

```bash
python3 clean_svg.py mein_logo.svg -o logo_ready.svg --close-paths
```

---

## License / Lizenz
MIT License © 2026 infobabadruck-lang
