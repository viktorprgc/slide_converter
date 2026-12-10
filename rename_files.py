#!/usr/bin/env python3

from pathlib import Path
import re
import unicodedata
import logging
import json

spath = Path('/mnt/t/victor/lam/pato_esp/')
#spath = Path('/mnt/t/victor/lam/pato_ger/')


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

if len(orphans) > 0:
    for fpath in orphans:
        parts = fpath.stem.split(" ")
        stem = fpath.stem
        no = parts[0]

    #    dir_path = spath / stem
        fname = unicodedata.normalize("NFKD", stem)
        print('=======================')
        print(fname)

        if dir_path.is_dir():
            logger.error("directory already exists")
        else:
            original_dir = spath / no
            original_mirax = spath / f"{no}.mrxs"

            assert original_mirax.exists()

            logging.warning(f"renaming {original_dir} to {dir_path} and deleting {original_mirax}")

    #        original_dir.rename(dir_path)
    #        original_mirax.unlink()

for mirax in spath.glob("*.mrxs"):
    stem = mirax.stem

    direc = spath / stem

    assert direc.is_dir()
    
#    logging.warning(f"file {mirax} points at dir {direc}")

    norm = unicodedata.normalize("NFKD", stem)
    norm = "".join(c for c in norm if not unicodedata.combining(c))
    norm = norm.lower().strip()
    norm = norm.replace(" ", "_")


    target_mirax = spath /f"{norm}.mrxs"
    target_direc = spath / norm

    logging.warning(f"moving file {mirax} to {target_mirax}")
    logging.warning(f"moving dir {direc} to {target_direc}")

    mirax.rename(target_mirax)
    direc.rename(target_direc)
