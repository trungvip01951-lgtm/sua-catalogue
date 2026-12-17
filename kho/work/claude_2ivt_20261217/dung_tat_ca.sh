#!/bin/bash
# Dựng lại cả 3 hãng: bash dung_tat_ca.sh <gốc kho>  (chạy trong thư mục việc)
set -e; K=$1; PY=${PY:-$HOME/cfenv/bin/python}
$PY -I tao_du_lieu.py $K $PWD >/dev/null
mk(){ $PY -B -X utf8 $K/tools/ve_duong_cong.py --du-lieu 2IVT-MHI.xlsx --hang $1 --ra $2 --model "$3" --kieu bieu_do --rong-pt $4 --cao-pt $5 --khong-tieu-de >/dev/null 2>&1 || { echo "LỖI biểu đồ $2"; exit 1; }; }
ALL="2IVT-405 2 pumps,2IVT-803 2 pumps,2IVT-804 2 pumps,2IVT-1604 2 pumps"
for c in 405 803 804 1604; do M="2IVT-$c 1 pump,2IVT-$c 2 pumps"; mk PEROTAC chart_$c.pdf "$M" 380 300; mk REDPUMP RP/chart_$c.pdf "$M" 306 270; mk AQUARIS AQ/chart_$c.pdf "$M" 527 215; done
mk PEROTAC chart_tong.pdf "${ALL//2 pumps/1 pump}" 470 280; mk REDPUMP RP/chart_tong.pdf "$ALL" 420 260; mk AQUARIS AQ/chart_tong.pdf "$ALL" ${AQ_TONG:-527 290}
S=" - Cụm tăng áp biến tần 2IVT-MHI (UNG VIEN 01).pdf"
$PY -B -X utf8 build_2ivt.py $K $PWD "PEROTAC$S"
for H in REDPUMP AQUARIS; do $PY -B -X utf8 build_hang.py $K $PWD $H "$H$S"; done
echo DỰNG XONG
