#!/bin/bash
# uso: still.sh comp id frames...
comp=$1; id=$2; shift 2
cd /home/claude/ppw
for fr in "$@"; do npx remotion still src/index.ts $comp /tmp/s_${id}_$fr.png --frame=$fr --props="{\"id\":\"$id\"}" --log=error 2>&1 | grep -iv "memory\|docker\|lower" | tail -3; done
python3 - "$id" "$@" <<'PY'
import sys
from PIL import Image, ImageDraw
id=sys.argv[1]; fs=sys.argv[2:]
c=Image.new('RGB',(270*len(fs),480)); d=ImageDraw.Draw(c)
for i,f in enumerate(fs):
    c.paste(Image.open(f'/tmp/s_{id}_{f}.png').resize((270,480)),(i*270,0))
    for y in (290,1250): d.line([(i*270,y/4),(i*270+270,y/4)],fill=(255,0,0))
c.save(f'/tmp/sheet_{id}.png')
PY
