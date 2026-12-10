#!/bin/bash

direct="/mnt/t/victor/lam_compr/"

while true; do
    file="$direct$(ls -t "$direct" | head -n1)"
    ls -l "$file" | grep '^d' >/dev/null 2>&1 &&\
        echo "[$(date +%H:%M)]" "$(du -m -d0 "$file")"
done
