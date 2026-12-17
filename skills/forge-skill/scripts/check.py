#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.13"
# dependencies = []
# ///
"""Check every skill under a library folder against the house standard. Read-only.

Errors fail (exit 1). Warnings are judgment calls and do not. Folders without
their own SKILL.md (vendored plugin bundles) are skipped.
"""

import argparse
import os
import re
import sys
from pathlib import Path

HEADER = "#!/usr/bin/env -S uv run --script\n# /// script\n"
SKIP = {"__pycache__", ".git", ".venv", "node_modules"}
HOME_PATH = re.compile(r"/(?:Users|home)/(?!<|name\b|you\b|user\b|username\b|alice\b|example\b)[a-z]\w+")
DATED = re.compile(r"\b(?:observed|verified|seen|since|happened|migrated|retired|as of)\s+(?:on\s+)?20\d\d-\d\d", re.I)


def files(folder):
    for base, dirs, names in os.walk(folder, followlinks=True):
        dirs[:] = [d for d in dirs if d not in SKIP]
        yield from (Path(base, name) for name in names)


def is_python_script(path, text):
    """Something meant to be run, not a module that other scripts import."""
    first = text.split("\n", 1)[0]
    if path.suffix != ".py":
        return first.startswith("#!") and ("python" in first or "uv run" in first)
    return first.startswith("#!") or '__name__ == "__main__"' in text or path.name.startswith("test_")


def check(folder):
    """(errors, warnings) for one skill."""
    errors, warnings = [], []
    text = (folder / "SKILL.md").read_text()
    front = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not front:
        return ["SKILL.md has no frontmatter"], []
    name = re.search(r"^name:\s*[\"']?([^\"'\n]+)", front[1], re.M)
    if not name or name[1].strip() != folder.name:
        errors.append("frontmatter name differs from the folder name")
    found = re.search(r"^description:\s*(.*?)(?=^[\w-]+:|\Z)", front[1], re.M | re.S)
    description = found[1].strip() if found else ""
    if not 1 <= len(description) <= 1024:
        errors.append(f"description is {len(description)} characters; it must be 1 to 1024")
    elif len(description) > 500:
        warnings.append(f"description is {len(description)} characters; aim for under 500")
    if text.count("\n") > 500:
        warnings.append(f"SKILL.md has {text.count(chr(10))} lines; move what only some runs need to references/")

    public = folder.is_symlink()
    for path in files(folder):
        where = path.relative_to(folder)
        if path.suffix == ".md":
            body = path.read_text(errors="replace")
            prose = re.sub(r"```.*?```", "", body, flags=re.S)
            if path.name == "SKILL.md" and "\u2014" in body:
                errors.append(f"{where}: em dash")
            if re.search(r"python3?(?: -\w)* \S*scripts/\w", body):
                errors.append(f"{where}: runs a bundled script with python; use `uv run --script`")
            for target in re.findall(r"\]\(((?:\.\./|references/|scripts/|assets/)[^)#\s]+)", prose):
                if not (path.parent / target).exists():
                    errors.append(f"{where}: link to missing {target}")
            if path.name == "SKILL.md" and DATED.search(prose):
                warnings.append(f"{where}: dated history ({DATED.search(prose)[0]})")
            if public and HOME_PATH.search(body):
                errors.append(f"{where}: home folder path in a public skill ({HOME_PATH.search(body)[0]})")
        elif path.suffix == ".py" or (not path.suffix and os.access(path, os.X_OK)):
            code = path.read_text(errors="replace")
            if is_python_script(path, code):
                if not code.startswith(HEADER):
                    errors.append(f"{where}: needs the uv script header (forge-skill assets/script.py)")
                elif not os.access(path, os.X_OK):
                    errors.append(f"{where}: not executable")
    return errors, warnings


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("library", type=Path, help="folder holding one folder per skill")
    parser.add_argument("--quiet", action="store_true", help="only errors")
    args = parser.parse_args()
    folders = sorted(f for f in args.library.iterdir() if (f / "SKILL.md").is_file())
    if not folders:
        sys.exit(f"check: no skills in {args.library}")
    failed = 0
    for folder in folders:
        errors, warnings = check(folder)
        failed += bool(errors)
        for kind, lines in (("ERROR", errors), ("warn ", [] if args.quiet else warnings)):
            for line in lines:
                print(f"{kind}  {folder.name}: {line}")
    print(f"{len(folders)} skills checked, {failed} with errors", file=sys.stderr)
    return int(failed > 0)


if __name__ == "__main__":
    sys.exit(main())
