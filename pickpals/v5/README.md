# Pick Pals v5 (código de produção)

Projeto Remotion separado (`ppw`). Usa também `atlas-motion/src/pp/{PickPals,Toon,ToonEp}.tsx` e as fontes `atlas-motion/public/pp/Fredoka-*.ttf`.

Montar:
1. `mkdir -p ppw/src ppw/public/pp` e copiar `src/*` daqui + `PickPals.tsx`, `Toon.tsx`, `ToonEp.tsx` e as fontes Fredoka.
2. `package.json`, `remotion.config.ts`, `tsconfig.json` na raiz do `ppw`; `npm install`.
3. Kokoro: `pip install kokoro-onnx soundfile scipy` e os arquivos `kokoro-v1.0.onnx` e `voices-v1.0.bin` em `/home/claude/tts`.
4. Áudio + dados: `python3 pp2.py wr07` (lê `eps/wr07.json`, grava `ppw/public/pp/wr07/`).
5. Render: `npx remotion render src/index.ts WhichOne out/wr07.mp4 --props='{"id":"wr07"}' --concurrency=2 --crf=20`.

Cenas: `Scenes.tsx` (39 cenas, lotes 1–4). Episódios: `eps/wr01–wr13`, `dn01–dn03`.
Recuperado em 01/12/2026 a partir do histórico do chat de 28/11 (o .tgz não tinha sido salvo no repo).
