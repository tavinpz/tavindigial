#!/bin/bash
# Mix do SNB (voz + sfx + cama). Cama mais alta com ducking forte: 93 -> ~11 buracos no #09, cama ~20 dB abaixo da voz durante a fala.
cd "$1" && ffmpeg -y -v error -i voz_longo.wav -i sfx.wav -i cama.wav -filter_complex "[0:a]aresample=48000,asplit=3[v][v2][v3];[2:a]volume=1.4[c];[c][v3]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=250[cd];[1:a]volume=0.8[s];[s][v]sidechaincompress=threshold=0.08:ratio=2.5:release=300[sd];[sd][cd][v2]amix=inputs=3:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=6[a]" -map "[a]" mix3.m4a
