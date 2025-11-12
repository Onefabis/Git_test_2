"""
Rules:
- Ignore folders starting with '.' (e.g. .git, .obsidian).
- In root-level _static/static - delete only images NOT referenced in .md files.
- In any other folders (including nested _static/static) → delete ALL image files.
- Dry-run by default; use --delete to actually remove files.
"""

import argparse
import os
import re
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

IMG_EXTS = {"png", "jpg", "jpeg", "bmp", "tga", "gif", "webp", "svg"}
MD_IMG_RE = re.compile(
    r"""!\[[^\]]*\]\(\s*([^)]+)\s*\)|<img[^>]+src=["']([^"']+)["']""",
    re.I | re.X,
)
URL_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*://")


def skip_dir(name):
    return name.startswith(".")


def is_image(p): 
    return p.suffix.lower().lstrip(".") in IMG_EXTS


def walk(root, include_files=False):
    for d, dirs, files in os.walk(root):
        dirs[:] = [n for n in dirs if not skip_dir(n)]
        if include_files:
            for f in files: yield Path(d) / f
        else: yield Path(d)


def read_text(p):
    try: 
        return p.read_text(encoding="utf-8", errors="ignore")
    except: 
        return ""


def normalize(ref, md_path, root):
    if not ref or URL_RE.match(ref) or ref.startswith("data:"): return ""
    ref = ref.split()[0].split("?")[0].replace("\\", "/")
    if ref.startswith("/"): return str((root / ref.lstrip("/")).resolve())
    return str((md_path.parent / ref).resolve())


def scan_md(md_files, root, workers=8):
    refs, names = set(), set()

    def one(md):
        text = read_text(md)
        for m in MD_IMG_RE.finditer(text):
            ref = next((g for g in m.groups() if g), None)
            if not ref: continue
            p = normalize(ref, md, root)
            if not p: continue
            pp = Path(p)
            if is_image(pp):
                refs.add(str(pp))
                names.add(pp.name)
    with ThreadPoolExecutor(max_workers=workers) as ex: ex.map(one, md_files)
    return refs, names


def collect_files(root, predicate):
    return [p for p in walk(root, include_files=True) if predicate(p)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", "-r", default=".", help="Sphinx root folder")
    ap.add_argument("--delete", action="store_true", help="Actually delete")
    ap.add_argument("--workers", type=int, default=8)
    args = ap.parse_args()

    root = Path(args.root).resolve()
    static_names = {"_static", "static"}

    print(f"Root: {root}\nExts: {sorted(IMG_EXTS)}\n{'DELETING' if args.delete else 'Dry-run'}\n")

    # collect markdown files
    md_files = [p for p in walk(root, include_files=True) if p.suffix.lower() == ".md"]
    if not md_files:
        print("No markdown files found.")
        return

    refs, ref_names = scan_md(md_files, root, args.workers)

    # find root-level _static/static
    root_static_dirs = [root / d for d in os.listdir(root) if (root / d).is_dir() and d in static_names]

    # collect unused images in those static dirs
    unused = []
    for sd in root_static_dirs:
        imgs = [p for p in walk(sd, include_files=True) if is_image(p)]
        used = {p for p in imgs if str(p) in refs or p.name in ref_names}
        unused += sorted(set(imgs) - used)

    # collect all images outside any static dirs
    outside = []
    for p in collect_files(root, is_image):
        parts = p.relative_to(root).parts
        if any(skip_dir(part) for part in parts):
            continue
        # inside any static folder (root or nested)
        if any(s in parts for s in static_names):
            # only keep if NOT referenced
            if str(p) not in refs and p.name not in ref_names:
                outside.append(p)
            continue
        # normal folders (non-dot, non-static)
        outside.append(p)

    to_delete = sorted(set(unused + outside))

    print(f"Found {len(unused)} unused images in root static.")
    print(f"Found {len(outside)} images outside or in nested statics.\n")

    for p in to_delete:
        if args.delete:
            try:
                p.unlink()
                print("[DEL]", p)
            except Exception as e:
                print("[ERR]", p, e)
        else:
            print("[DRY]", p)

    print(f"\n{'Deleted' if args.delete else 'Would delete'} {len(to_delete)} files.")


if __name__ == "__main__":
    main()
