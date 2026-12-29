# Personagem oficial novo (barbeiro realista, desde 29/12/2026)
Aprovado pelo dono: cabelo branco, barba fechada, polo preta com a logo. Pessoa ficticia (imagem de IA). Nao voltar ao boneco nem ao papel dobrado.
- `personagem.jpg` = b2.jpg (base); `maos.jpg` = close das maos (NAO mostrar o topo esquerdo: tem outro rosto).
- `junta.py` monta ele na foto da barbearia; `camadas.py` grava as camadas .npy. A foto da barbearia (`loja.png`) NAO vai para o repositorio (publico): esta nos envios da conversa.
- `rosto.py` anima boca (abre, fecha, bico), pisca; `cenas.py` faz camera, letras e cor de cinema; `som.py` musica e voz; `gerar.sh` gera tudo.
- Ordem: roteiro em `roteiros/<nome>.py` -> `V=<nome> python3 voz.py` -> `cenas.py capa` -> `som.py` -> `gerar.sh`. Nos scripts, trocar 'antes' pelo nome e ajustar CENAS e PASSO.
- Antes de postar o PRIMEIRO, ele quer ver aqui no chat.
