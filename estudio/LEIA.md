# Estúdio das aulas de barbearia

Faz vídeos 3D verticais (1080x1920, ~40 s) com o personagem da Moura Studio.

## Regras do dono (sempre)
- Mesmo personagem no estilo CINEMA (`cinema.py`), mesmo rosto, camisa da Moura Studio. Nunca usar outros personagens. Nada de papel dobrado (o modo antigo só existe com PAPEL=1).
- Português do Brasil, passo a passo completo desde o começo (não é resumo).
- Capa diferente em cada vídeo, combinando com o roteiro.
- Última fala = pergunta que convida a escrever a dúvida nos comentários.
- No fim: "Quer aprender mais? Acesse nosso Instagram" + @gersonbarber7_ (já entra sozinho).
- Postar só no TikTok "Previsão ou roteiro?". Instagram só quando ele conectar @gersonbarber7_ e pedir.
- 2 vídeos por dia, no horário de ~17h40 (pedido dele em 27/12/2026). Legenda sempre com as 6 hashtags dele: #animação #animação3d #historia #historiaanimada #finalinesperado #entretenimentoemdobro.
- Química/pele: conferir a regra oficial antes; mandar seguir o rótulo, fazer teste de mecha/alergia; formol para alisar é proibido.
- Não refazer o nevou básico (já existe).

## Produzir
1. Máquina nova: `bash preparar.sh`
2. Copie `roteiros/americano.py` para `roteiros/<nome>.py`: 8 falas (abertura, 6 passos, pergunta), `PASSOS` com índice da fala, corte, ferramenta e etiqueta (exemplos em `passos.py`), cor, título e número da aula. Modelos especiais: `TS`/`QM` em `anim.py`, `quim.py`, `barba()`.
   - Uma fala nova precisa combinar com o que aparece; ferramenta que não existe: crie antes.
3. `bash fazer.sh <nome>` em segundo plano (cerca de 1 hora). Resultado em `trab/<nome>/`.
4. Confira ANTES de postar: `voz.log` (a transcrição bate com o texto), `capa.jpg` e `folha.jpg` (quadros do vídeo todo).
5. Copie `final.mp4` para `../videos/aula-<nome>.mp4` e a capa para `../ref/capa-aula-<nome>.jpg`; commit e push.
6. Poste pela URL raw do GitHub depois de confirmar que ela responde e é igual ao arquivo. Legenda no modelo da `FILA.md`.
7. Marque na `FILA.md`, commit e push.
- `CABECA=.83` no roteiro encolhe só a cabeça do cliente na montagem (cabelo alto ou tesoura no topo não ficam atrás da placa).
