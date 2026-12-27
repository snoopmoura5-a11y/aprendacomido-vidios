# Site de aulas (artefato privado)
- `v/` guarda versões leves dos vídeos (fora do git): `ffmpeg -i ../videos/X.mp4 -vf scale=540:960 -c:v libx264 -preset veryfast -crf 28 -c:a aac -b:a 80k -movflags +faststart v/X.mp4`
- Aula nova: vídeo em `v/`, capa 400x711 em `c/<chave>.webp`, e uma linha em `CATS` no `index.html`.
- É site para APRENDER a cortar cabelo. Não é de agendamento.
