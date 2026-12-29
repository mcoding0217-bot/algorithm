# 화면 사진: bash src/tools/shot.sh 폭 높이 페이지... → $TEMP/shot/<페이지>.png
W=$1; H=$2; shift 2; mkdir -p "$TEMP/shot"; O=$(cygpath -m "$TEMP/shot")
for p in "$@"; do "/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" --headless=new --disable-gpu --hide-scrollbars --user-data-dir="$O/u_$p" --window-size=$W,$H --screenshot="$O/$p.png" "file:///$(pwd -W)/$p/index.html" 2>/dev/null & done; wait; echo "$O"
