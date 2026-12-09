#!/bin/bash

FILE="$HOME/tensv_masv/Hoso/tailieu/baocao.csv"

if [ -f "$FILE" ]; then
    echo "File baocao.csv ton tai"
    wc -l "$FILE"
else
    echo "Khong tim thay file"
fi
