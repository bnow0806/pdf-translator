#!/bin/bash
# PDF 번역기를 열 때 함께 불린다. 이미 켜져 있으면 아무것도 하지 않는다
export PATH="$HOME/.local/bin:$PATH"
cd "$(dirname "$(readlink -f "$0")")" || exit 1
curl -s -m 2 -o /dev/null http://127.0.0.1:8765/api/health && exit 0
exec python3 server.py --no-browser --port 8765 >/tmp/pdf-translator-server.log 2>&1 </dev/null
