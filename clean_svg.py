import argparse
import xml.etree.ElementTree as ET
from pathlib import Path

SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)


def clean_svg(input_path: Path, output_path: Path, close_paths: bool = False) -> None:
    tree = ET.parse(input_path)
    root = tree.getroot()

    seen_paths = set()
    removed_duplicates = 0
    closed_count = 0

    for parent in root.iter():
        to_remove = []
        for child in list(parent):
            if child.tag == f"{{{SVG_NS}}}path":
                d_attr = child.attrib.get("d", "").strip()
                normalized_d = " ".join(d_attr.split())

                if not normalized_d:
                    to_remove.append(child)
                    continue

                if normalized_d in seen_paths:
                    to_remove.append(child)
                    removed_duplicates += 1
                    continue

                seen_paths.add(normalized_d)

                if close_paths and not normalized_d.lower().endswith("z"):
                    child.attrib["d"] = normalized_d + " Z"
                    closed_count += 1

        for elem in to_remove:
            parent.remove(elem)

    tree.write(output_path, encoding="utf-8", xml_declaration=True)
    print(f"Fertig: {output_path}")
    print(f"- Entfernte doppelte/leere Pfade: {removed_duplicates}")
    if close_paths:
        print(f"- Geschlossene Pfade: {closed_count}")


def main():
    parser = argparse.ArgumentParser(
        description="Bereinigt SVG-Dateien für Schneideplotter und 3D-Druck-Inlays."
    )
    parser.add_argument("input", type=Path, help="Pfad zur Eingabe-SVG")
    parser.add_argument(
        "-o", "--output", type=Path, help="Pfad zur Ausgabe-SVG (Standard: *_clean.svg)"
    )
    parser.add_argument(
        "--close-paths",
        action="store_true",
        help="Hängt ein 'Z' an offene Pfade an (hilfreich für 3D-Extrusionen).",
    )
    args = parser.parse_args()

    output_path = args.output or args.input.with_name(f"{args.input.stem}_clean.svg")
    clean_svg(args.input, output_path, close_paths=args.close_paths)


if __name__ == "__main__":
    main()
