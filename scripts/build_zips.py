#!/usr/bin/env python3
"""Build and check the two release ZIPs. The folder thermomix-recipe-converter is the only source.

  python3 scripts/build_zips.py v1.3 [--out dist]    build both ZIPs, then check them
  python3 scripts/build_zips.py --check [--out dist] only check ZIPs that already exist

Exits with an error if a reference file is missing from either ZIP.
"""
import argparse
import json
import re
import sys
import zipfile
from pathlib import Path

NAME = "thermomix-recipe-converter"
ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / NAME
MANIFEST = ".claude-plugin/plugin.json"
# ZIP file name -> folder inside the ZIP that holds SKILL.md
ZIPS = {
    f"{NAME}.zip": NAME,
    f"{NAME}-plugin.zip": f"skills/{NAME}",
}
REFERENCE = re.compile(r"reference/[\w./-]+\.md")


def source_files():
    return sorted(p for p in SOURCE.rglob("*")
                  if p.is_file() and not any(part.startswith(".") for part in p.relative_to(SOURCE).parts))


def manifest(tag):
    version = tag.removeprefix("v")
    if not re.fullmatch(r"\d+(\.\d+)+([-+][\w.-]+)?", version):
        sys.exit(f"ERROR: '{tag}' is not a version tag such as v1.3")
    text = (SOURCE / "SKILL.md").read_text(encoding="utf-8")
    found = re.search(r"^description: (.+)$", text, re.M)
    if not found:
        sys.exit("ERROR: no description in SKILL.md")
    data = {"name": NAME, "description": found[1].strip(), "version": version}
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def build(out, tag):
    plugin_json = manifest(tag)
    out.mkdir(parents=True, exist_ok=True)
    for zip_name, folder in ZIPS.items():
        with zipfile.ZipFile(out / zip_name, "w", zipfile.ZIP_DEFLATED) as z:
            if zip_name.endswith("-plugin.zip"):
                z.writestr(MANIFEST, plugin_json)
            for path in source_files():
                z.write(path, f"{folder}/{path.relative_to(SOURCE).as_posix()}")


def check(out):
    errors = []
    expected = {p.relative_to(SOURCE).as_posix() for p in source_files()}
    # Files named in SKILL.md or in a reference file must exist, also if they are missing from the source.
    for path in source_files():
        if path.suffix == ".md":
            expected |= set(REFERENCE.findall(path.read_text(encoding="utf-8")))
    for zip_name, folder in ZIPS.items():
        with zipfile.ZipFile(out / zip_name) as z:
            names = set(z.namelist())
            missing = sorted(f for f in expected if f"{folder}/{f}" not in names)
            errors += [f"{zip_name}: {f} is missing" for f in missing]
            if zip_name.endswith("-plugin.zip"):
                if MANIFEST not in names:
                    errors.append(f"{zip_name}: {MANIFEST} is missing")
                elif not {"name", "description", "version"} <= json.loads(z.read(MANIFEST)).keys():
                    errors.append(f"{zip_name}: {MANIFEST} is incomplete")
        if not missing:
            refs = sum(f.startswith("reference/") for f in expected)
            print(f"OK  {zip_name}: SKILL.md and {refs} reference files")
    if errors:
        sys.exit("\n".join(f"ERROR: {e}" for e in errors))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("tag", nargs="?", help="version tag, for example v1.3")
    parser.add_argument("--out", type=Path, default=ROOT / "dist")
    parser.add_argument("--check", action="store_true", help="only check existing ZIPs")
    args = parser.parse_args()
    if not args.check:
        if not args.tag:
            parser.error("give a version tag, for example v1.3")
        build(args.out, args.tag)
    check(args.out)


if __name__ == "__main__":
    main()
