#!/bin/bash

INPUT_DIR='/mnt/t/Victor/lam/pato_ger'
OUTPUT_DIR='/mnt/t/Victor/lam_compr'

proc_img()
{
    while IFS= read -r file_stem; do
        echo "Processing $file_stem"
        python3 ../convslide "${INPUT_DIR}/${file_stem}.mrxs" "${OUTPUT_DIR}" \
        --raw-compression 9 --tiff-compression 0.2 --max-cached-tiles 512
    done < "./chunks/xan"
}

function running {
    echo "$(date +[%H:%M])" "running"
    echo "============================"
}

function stopped {
    echo "Finished."
    ls ${OUTPUT_DIR} -t | head -n5
    
}

while true; do
    pgrep java 1>&2 2>/dev/null && running || break
    sleep 10
done

stopped
proc_img
