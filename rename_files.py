#!/usr/bin/env python3

import re
import unicodedata
import logging
import json
import sys
import argparse
from pathlib import Path

def find_orphans(path: Path) -> list:
    """Goes thru `path` , finds .mrxs files and tries to find
    the corresponding directory inside of `path`

    """

    n_mrxs = 0; n_dirs = 0
    orphans = []

    for mirax in spath.glob('*.mrxs'):
        stem = mirax.stem
        direc = spath / stem
        
        msg = f"{mirax} ->"

        if direc.is_dir():
            msg = msg + f" {direc}"
            logging.warning(msg)
            n_dirs += 1
        else:
            msg = msg + " [XXX]"
            logging.error(msg)
            orphans.append(mirax)

        n_mrxs += 1

    logging.warning(f"Number of files: {n_mrxs}")
    logging.warning(f"Number of directories: {n_dirs}")
    logging.warning(f"Number of orphans: {len(orphans)}")
    
    assert len(orphans) > 0

    return orphans

def fix_orphans(orphans: list, dry=False) -> None:
    """For each orphan .mrxs file finds the corresponding directory and renames
    them according to the .mrxs file stem

    """
    for fpath in orphans:
        parts = fpath.stem.split(" ")
        stem = fpath.stem
        no = parts[0]

        dir_path = spath / stem

        assert not dir_path.is_dir()

        original_dir = spath / no
        original_mirax = spath / f"{no}.mrxs"

        assert original_mirax.exists()

        logging.warning(f"renaming {original_dir} to {dir_path} and deleting {original_mirax}")

    if not dry:
        original_dir.rename(dir_path)
        original_mirax.unlink()

def rename_files(spath: Path, dry=False) -> None:
    """Normalizes the filenames to unicode and substitutes
        spaces for underscores and then renames everything

    """
    for mirax in spath.glob("*.mrxs"):
        stem = mirax.stem

        direc = spath / stem

        assert direc.is_dir()
        
        norm = unicodedata.normalize("NFKD", stem)
        norm = "".join(c for c in norm if not unicodedata.combining(c))
        norm = norm.lower().strip()
        norm = norm.replace(" ", "_")

        target_mirax = spath / f"{norm}.mrxs"
        target_direc = spath / f"{norm}"

        logging.warning(f"moving file {mirax} to {target_mirax}")
        logging.warning(f"moving dir {direc} to {target_direc}")

        if not dry:
            mirax.rename(target_mirax)
            direc.rename(target_direc)

def main() -> int:
    parser = argparse.ArgumentParser()
    
    parser.add_argument(
        "path",
        type=Path,
        help="directory with the slides"
    )

    parser.add_argument(
        "--dry",
        action="store_true",
        help="don't actually rename anything"
    )

    args = parser.parse_args()
    
    fix_orphans(find_orphans(args.path), dry=args.dry)

    assert 
    

