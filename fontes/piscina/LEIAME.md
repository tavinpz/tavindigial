# Fontes da página e dos criativos da Piscina no Ponto

- v3/montar.py monta public/piscina/index.html a partir de v2/index.html (base), v3/corpo.html, v3/extra.css e v3/extra.js.
- Para rodar: copie public/piscina/img e public/piscina/f para dentro de v3/, rode `python3 montar.py` e copie v3/index.html para public/piscina/.
- v3/criativos/gerar.py gera criativos.html; render.py tira as imagens (imagens) e filma os vídeos (video v1 15, video v2 11). Precisa de Chrome, Playwright e ffmpeg.

## video2 (27/12/2026)
Partes da edição do vídeo novo (Beto e Lívia) que saem daqui.
- `roteiro.md`: roteiro de 30 s, ganchos e prompts dos clipes que o Gustavo gera.
- `capturar.py`: tira as telas reais do app (pasta `telas/`, não versionada).
- `comp.py`: gera `comp.html?c=app|medidas|ordem|fim` (tela do app, gráficos e cartão final).
- `filmar.py`: filma quadro a quadro e gera o mp4. `story.py`: storyboard de uma tela.
Rodar a partir de uma pasta irmã de `v3/` (usa `../v3/f` e `../v3/img`).
