#!/usr/bin/env bash

ORIG_DIR='/mnt/t/Victor/lam/pato_ger'
COMPRESSED_DIR='/mnt/t/Victor/lam_compr'

compr=( $(du -BM ${COMPRESSED_DIR}/* | cut --fields 1) )

orig=( $(cat done | xargs -I chunkfile cat chunks/chunkfile |\
    xargs -I directory du -d0 -BM ${ORIG_DIR}/directory |\
    cut --fields 1) )

len_orig=$(ls ${ORIG_DIR} | wc -l)
len_comp=$(ls ${COMPRESSED_DIR} | wc -l)

round()
{
    printf %.2f "$1"
}


if [[ ${#orig[@]} == ${#compr[@]} ]]; then
    n_files=$(ls ${COMPRESSED_DIR} | wc -l)

    IFS=+
    sum_orig=$(echo "${orig[*]}"|bc -l)
    sum_compr=$(echo "${compr[*]}"|bc -l)
    mean_orig=$(echo $sum_orig "/" $n_files|bc -l)
    mean_compr=$(echo $sum_compr "/" $n_files|bc -l)
    reduction=$(echo $sum_orig "/" $sum_compr |bc -l)
fi

echo "$len_comp arquivos comprimidos de $len_orig"
echo "Ocorreu uma redução de tamanho de $(round $reduction) vezes."
echo "Tamanho original das imagens processadas:" $(round $sum_orig) "MBs"
echo "Tamanho após compressão:" $(round $sum_compr) "MBs"
echo "Tamanho médio das imagens antes:" $(round $mean_orig)
echo "Tamanho médio das imagens depois:" $(round $mean_compr)
