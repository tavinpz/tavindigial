#!/bin/bash
# Mix do SNB (voz + sfx + cama). 09/12: cama 3.0 com ducking ratio 6 (release 180 ms) -> 0 buracos de som no #11 (antes 27-28 com cama 1.4).
cd "$1" && ffmpeg -y -v error -i voz_longo.wav -i sfx.wav -i cama.wav -filter_complex "[0:a]aresample=48000,asplit=3[v][v2][v3];[2:a]volume=3.0[c];[c][v3]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=180[cd];[1:a]volume=0.8[s];[s][v]sidechaincompress=threshold=0.08:ratio=2.5:release=300[sd];[sd][cd][v2]amix=inputs=3:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=6[a]" -map "[a]" mix3.m4a
