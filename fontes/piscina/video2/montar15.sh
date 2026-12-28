#!/bin/bash
# Anúncio de 15 s: B1 + L1 + tela do app com a voz da L5 + L5 + cartão final, com a trilha de legendas por cima.
# O áudio de cada trecho é cortado no tamanho exato do vídeo (em quadros) para a boca não sair do tempo.
set -e
T=/tmp/m15; rm -rf $T; mkdir -p $T
W="-ar 48000 -ac 2 -c:a pcm_s16le"
ffmpeg -y -loglevel error -ss 0.3333 -t 4.5    -i clipes/B1.mp4 -vn -af "afade=t=in:d=0.02,afade=t=out:st=4.44:d=0.06,apad" -t 4.5 $W $T/a0.wav
ffmpeg -y -loglevel error -ss 1.0    -t 3.9583 -i clipes/L1.mp4 -vn -af "afade=t=in:d=0.03,afade=t=out:st=3.90:d=0.05,apad" -t 3.9583 $W $T/a1.wav
ffmpeg -y -loglevel error -i clipes/L5.mp4 -vn -af "atrim=1.20:3.30,asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st=2.04:d=0.06,adelay=250:all=1,apad" -t 3.8 $W $T/a2.wav
ffmpeg -y -loglevel error -ss 3.4583 -t 1.5417 -i clipes/L5.mp4 -vn -af "afade=t=in:d=0.03,afade=t=out:st=1.49:d=0.05,apad" -t 1.5417 $W $T/a3.wav
ffmpeg -y -loglevel error -f lavfi -i anullsrc=r=48000:cl=stereo -t 2.0 $W $T/a4.wav
for i in 0 1 2 3 4; do echo -n "a$i $(ffprobe -v error -show_entries format=duration -of csv=p=0 $T/a$i.wav)  "; done; echo
S="scale=1080:1920:flags=lanczos,fps=30,format=yuv420p"
ffmpeg -y -loglevel error -i clipes/B1.mp4 -i clipes/L1.mp4 -i clipes/L5.mp4 -i sai/app-limpo.mp4 -i sai/fim.mp4 -framerate 30 -i sai/q-trilha/%04d.png \
 -i $T/a0.wav -i $T/a1.wav -i $T/a2.wav -i $T/a3.wav -i $T/a4.wav -filter_complex "
[0:v]trim=start_frame=8:end_frame=116,setpts=PTS-STARTPTS,$S[v0];
[1:v]trim=start_frame=24:end_frame=119,setpts=PTS-STARTPTS,$S[v1];
[3:v]trim=start_frame=9:end_frame=180,setpts=(PTS-STARTPTS)/1.5,fps=30,format=yuv420p[v2];
[2:v]trim=start_frame=83:end_frame=120,setpts=PTS-STARTPTS,$S[v3];
[4:v]trim=start_frame=5:end_frame=65,setpts=PTS-STARTPTS,fps=30,format=yuv420p[v4];
[v0][v1][v2][v3][v4]concat=n=5:v=1:a=0[vc];
[vc][5:v]overlay=0:0:eof_action=pass[vout];
[6:a][7:a][8:a][9:a][10:a]concat=n=5:v=0:a=1[ac];
anoisesrc=color=pink:amplitude=0.012:r=48000,aformat=channel_layouts=stereo,atrim=0:15.8[nz];
[ac][nz]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-16:TP=-1.5:LRA=11[aout]
" -map "[vout]" -map "[aout]" -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -r 30 -c:a aac -b:a 160k -ar 48000 -movflags +faststart sai/anuncio15.mp4
