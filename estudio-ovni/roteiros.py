# Roteiros da série "Causos do Seu Tonico" — histórias de ET na fazenda
# Cada fala: (texto narrado, plano em cenas.py, efeitos)
#   efeitos: som=onomatopeia na tela, balao=fala em balão, flash=clarão, tremor=tremida
import cenas as Z

CAUSOS = {
 'agroglifos': dict(
  titulo='OS AGROGLIFOS DO SUL', caso='CASO DOS AGROGLIFOS', onde='IPUAÇU (SC) E PRUDENTÓPOLIS (PR) · BRASIL', ano='2008 a 2025', cor=(232, 178, 48),
  fontes=['g1 SC, 04/11/2025: "Figura geométrica aparece em plantação de trigo na capital dos agroglifos"',
          'g1 PR, 14/10/2015: "Lavoura com figura supostamente feita por ETs vira atração turística"',
          'g1 PR, 28/09/2016: "Figuras misteriosas surgem de novo em lavoura de trigo em Prudentópolis"'],
  falas=[
   ("Hoje o causo é dos agroglifos: desenhos gigantes que aparecem no trigo, de uma noite pra outra, aqui no Sul do Brasil.", lambda: Z.varanda('fechada'), dict(lente=1.0)),
   ("Tudo começou em 2008, em Ipuaçu, no oeste de Santa Catarina. Desde então, quase todo ano, no fim de outubro, aparece um desenho novo na lavoura.", Z.t_outubro, dict(som='MUUU!', anda=(2.6, 0.7), cam='lado')),
   ("Os ufólogos dizem que, antes dos desenhos, o povo vê luzes estranhas no céu.", Z.t_luz, dict(flash=True, varre=True, cam='aproxima')),
   ("E juram que no lugar não fica pegada, nem marca de roda, nem de máquina.", Z.t_zumbido, dict(som='ZZZUMMM', tremor=True, cam='sobe')),
   ("Em outubro de 2015, foi a vez de Prudentópolis, no Paraná. Os círculos surgiram de uma noite pra outra numa lavoura de trigo.", Z.t_desenho, dict(lente=1.0, cam='orbita')),
   ("Só no primeiro dia, mais de mil pessoas foram ver. E o dono do lugar brincou: virou ponto turístico!", Z.t_turistas, dict(som='CLICK! CLICK!', cam='lado')),
   ("Um professor disse que dava pra fazer tudo com uma estaca e uma corda. Um ufólogo jurou que era sinal de extraterrestre.", Z.t_professor, dict(cam='lado', cam_amt=0.6)),
   ("Mas no ano seguinte apareceu outro desenho na cidade. O dono da lavoura olhou as câmeras da rodovia e reconheceu a caminhonete dos amigos. Era trote!", Z.t_trote, dict(cctv=True, som='TROTE!', cam='parado', carro_anda=3.0)),
   ("E aí? Os agroglifos são coisa de ET ou de gente? Escreve aí nos comentários.", lambda: Z.varanda('fechada', braco=True), dict(cam='afasta', lente=1.0)),
  ]),
 'luzes': dict(
  titulo='AS LUZES DAS SETE', cor=(90, 170, 255),
  inspiracao='Inspirado em relatos de luzes que aparecem toda noite sobre propriedades rurais, como em Campo Grande (MS).',
  falas=[
   ("Faz três meses que eu não durmo direito. E a culpa é das luzes das sete.", lambda: Z.varanda('aberta', 'arregalado'), {}),
   ("Toda noite, às sete horas em ponto, aparecem três luzes em cima da serra.", Z.l_serra, dict(som='DING!')),
   ("Uma vermelha, uma azul e uma branca. Ficam dançando no céu até umas nove e meia, e somem.", Z.l_danca, dict(som='VUUSH!')),
   ("Liguei pra clube de astronomia, chamei pesquisador. Um disse que era satélite, outro que era drone. Ninguém explicou nada.", Z.l_telefone, dict(balao='Deve ser satélite...')),
   ("Aí uma noite eu peguei a lanterna e subi a serra pra ver de perto.", Z.l_subida, {}),
   ("Quando cheguei lá em cima, as três luzes desceram e pararam bem na frente da minha cara.", Z.l_cara, dict(flash=True, tremor=True)),
   ("Eram três bichinhos verdes, cada um com uma lanterna. E um deles tava tirando foto da minha casa!", Z.l_ets, dict(som='FLASH!', flash=True)),
   ("Pra eles, as luzes estranhas eram as da minha fazenda. O disco voador era eu!", Z.l_vista, dict(balao='Olha lá o OVNI!')),
   ("Agora toda noite a gente pisca a lanterna um pro outro. E você, já viu luz estranha no céu? Conta aqui nos comentários.", Z.l_pisca, dict(som='PISCA PISCA')),
  ]),
 'cerca': dict(
  titulo='A NOITE QUE A CERCA APAGOU', cor=(120, 230, 110),
  inspiracao='Inspirado em relatos de animais agitados, cerca elétrica danificada e luz forte no morro, como em Campo Largo (PR).',
  falas=[
   ("Ocês sabem por que a Mimosa é a vaca mais famosa da região? Eu conto.", lambda: Z.varanda('aberta'), {}),
   ("Era de madrugada quando o gado começou a mugir tudo junto. Coisa que eu nunca tinha visto.", Z.c_gado, dict(som='MUUUU!')),
   ("Fui ver a cerca elétrica. Tava desligada, com o fio derretido e retorcido.", Z.c_fio, dict(som='TZZZT!')),
   ("Aí escutei um barulho no mato. Créc, créc. Alguma coisa andando bem devagar.", Z.c_mato, dict(som='CRÉC... CRÉC...')),
   ("Lá no alto do morro acendeu uma luz forte, gigante, que clareou o pasto inteirinho.", Z.c_morro, dict(flash=True)),
   ("E a Mimosa, a minha vaca mais mansa, começou a subir. Flutuando, no meio da luz.", Z.c_flutua, dict(som='MUUU?!', tremor=True)),
   ("Eu corri gritando: larga a minha vaca!", Z.c_corre, dict(balao='LARGA A MINHA VACA!', tremor=True)),
   ("Na hora a luz apagou, e a Mimosa desceu de levinho no capim, como se nada tivesse acontecido.", Z.c_desce, {}),
   ("No outro dia ela deu vinte litros de leite a mais. E o leite brilhava no escuro.", Z.c_leite, dict(som='GLOW!', flash=True)),
   ("E aí, você teria coragem de tomar esse leite? Responde aí nos comentários.", lambda: Z.varanda('sorriso', braco=True), {}),
  ]),
}

CAUSOS.update({
 'roswell': dict(
  titulo='ROSWELL', caso='CASO ROSWELL', onde='RANCHO PERTO DE ROSWELL · NOVO MÉXICO · EUA', ano='1947', cor=(255, 120, 70),
  fontes=['Wikipedia (inglês): "Roswell incident"', 'Relatórios da Força Aérea dos EUA (anos 1990) sobre o Projeto Mogul'],
  falas=[
   ("Hoje o causo é o mais famoso do mundo: o Caso Roswell, nos Estados Unidos, em 1947.", lambda: Z.varanda('aberta'), {}),
   ("Em junho de 1947, o rancheiro Mac Brazel achou um monte de destroços espalhados no rancho: papel alumínio, borracha, fita e varetas de madeira.", Z.r_destrocos, dict(som='HÃ?!')),
   ("Ele levou o achado pro xerife de Roswell, que chamou a base aérea do Exército ali perto.", Z.r_xerife, dict(balao='Olha o que eu achei!')),
   ("No dia 8 de julho, a base anunciou: tinham recuperado um disco voador! A notícia correu o mundo.", ('jornal', 'ROSWELL DAILY RECORD', '8 DE JULHO DE 1947', ['EXÉRCITO CAPTURA', 'DISCO VOADOR', 'EM RANCHO!'], 'Notícia que rodou o mundo'), dict(som='EXTRA!', tremor=True)),
   ("Mas no dia seguinte o Exército mudou a versão: disse que era só um balão meteorológico.", Z.r_militares, dict(balao='Era só um balão!')),
   ("Em 1978, um ex-oficial disse que o balão era desculpa. Aí nasceu a história de nave caída, de corpo de ET e de autópsia. Nada disso teve prova.", Z.r_teoria, dict(som='TEORIA?', flash=True)),
   ("Nos anos noventa, a Força Aérea revelou o segredo: era o Projeto Mogul, uma fila de balões secretos que tentava escutar testes de bomba atômica da União Soviética.", Z.r_mogul, dict(som='SEGREDO!')),
   ("Hoje a cidade de Roswell vive do turismo de ET. E você, acha que foi balão ou disco voador? Comenta aí.", lambda: Z.varanda('sorriso', braco=True), {}),
  ]),
 'kelly': dict(
  titulo='KELLY', caso='CASO KELLY-HOPKINSVILLE', onde='FAZENDA EM KELLY · KENTUCKY · EUA', ano='1955', cor=(170, 230, 90),
  fontes=['Wikipedia (inglês): "Kelly–Hopkinsville encounter"', 'Jornal Kentucky New Era (1955), primeiro a noticiar'],
  falas=[
   ("Hoje o causo é o dos homenzinhos de Kelly, nos Estados Unidos, em 1955.", lambda: Z.varanda('aberta', 'arregalado'), {}),
   ("Na noite de 21 de agosto de 1955, numa fazenda perto de Kelly, no Kentucky, um dos visitantes contou que viu uma luz brilhante cair do céu, atrás das árvores.", Z.k_poco, dict(flash=True)),
   ("Pouco depois, a família disse que criaturas pequenas, de orelhas pontudas e olhos amarelos, começaram a aparecer na porta e nas janelas.", Z.k_janela, dict(som='NHEC...')),
   ("Os homens da casa contaram que passaram quase quatro horas atirando nelas.", Z.k_bang, dict(som='BANG! BANG!', tremor=True)),
   ("No meio da noite, cinco adultos e sete crianças fugiram até a delegacia de Hopkinsville.", Z.k_delegacia, dict(balao='Socorro! Tem ET lá em casa!')),
   ("Policiais e até militares foram até a fazenda. Acharam janela quebrada e buraco de bala. E nenhum ET.", Z.k_policia, {}),
   ("A Força Aérea classificou o caso como trote. E os céticos acham que as criaturas eram corujas: bicho pequeno, de orelha em pé e olho que brilha no escuro.", Z.k_corujas, dict(som='UHU! UHU!')),
   ("Hoje, a cidade de Kelly faz até festa em homenagem aos homenzinhos. E você? Acha que eram ETs ou corujas? Comenta aí.", lambda: Z.varanda('sorriso', braco=True), {}),
  ]),
 'villasboas': dict(
  titulo='VILLAS BOAS', caso='CASO VILLAS BOAS', onde='SÃO FRANCISCO DE SALES · MINAS GERAIS · BRASIL', ano='1957', cor=(255, 90, 90),
  fontes=['Wikipedia (inglês): "Antônio Vilas-Boas"', 'Relato registrado pelo médico Olavo Fontes em 1958'],
  falas=[
   ("Hoje o causo é brasileiro: o Caso Villas Boas, de Minas Gerais, em 1957. Um dos primeiros relatos de abdução do mundo.", lambda: Z.varanda('fechada'), dict(lente=1.0)),
   ("Antônio Villas Boas tinha vinte e três anos. Era agricultor em São Francisco de Sales e arava a terra de noite, pra fugir do calor.", Z.v_trator, dict(som='TRRRRR', cam='lado', arrasta=(1.8, 0.65))),
   ("Na noite de 15 de outubro, ele viu uma estrela vermelha no céu. E ela começou a chegar cada vez mais perto.", Z.v_estrela, dict(cam='lado')),
   ("Era uma nave em forma de ovo, com uma luz vermelha na frente e uma cúpula girando em cima. Ela desceu no campo e abriu três pernas.", Z.v_pouso, dict(som='VUUUMMM', tremor=True)),
   ("Ele tentou fugir no trator, mas o motor e os faróis apagaram.", Z.v_apagou, dict(som='TEC... TEC...')),
   ("Antônio contou que quatro seres de macacão cinza e capacete pegaram ele e levaram pra dentro da nave.", Z.v_seres, dict(tremor=True, cam='lado')),
   ("Lá dentro, disse que viu símbolos vermelhos na parede, que tiraram sangue do queixo dele, e que só foi solto de madrugada.", Z.v_dentro, dict(flash=True)),
   ("Em 1958, o médico Olavo Fontes ouviu a história e registrou tudo. E Antônio, que depois virou advogado, manteve o relato até o fim da vida.", Z.v_medico, {}),
   ("Será que foi verdade? Comenta aí o que você acha.", lambda: Z.varanda('fechada', braco=True), dict(cam='afasta', lente=1.0)),
  ]),
 'provence': dict(
  titulo='TRANS-EN-PROVENCE', caso='CASO TRANS-EN-PROVENCE', onde='TRANS-EN-PROVENCE · FRANÇA', ano='1981', cor=(120, 190, 255),
  fontes=['Wikipedia (inglês): "Trans-en-Provence case"', 'Relatório do GEPAN/CNES (agência espacial francesa)'],
  falas=[
   ("Hoje o causo é da França: o Caso Trans-en-Provence, de 1981, que uma revista chamou de o caso mais bem documentado de todos.", lambda: Z.varanda('aberta'), {}),
   ("No dia 8 de janeiro de 1981, às cinco da tarde, o agricultor Renato Nicolaï trabalhava no terreno dele quando ouviu um assobio estranho.", Z.p_assobio, dict(som='FIIIUUU')),
   ("Ele viu um objeto cor de chumbo, com forma de dois pratos virados um sobre o outro, pousar a uns cinquenta metros dele.", Z.p_pousa, dict(tremor=True)),
   ("Quase na mesma hora, a coisa decolou, passou por cima das árvores e sumiu.", Z.p_decola, dict(som='VUUSH!')),
   ("No chão ficaram marcas redondas, queimadas. No dia seguinte, a polícia francesa fotografou tudo e recolheu terra e plantas.", Z.p_policia, dict(som='CLICK!')),
   ("O GEPAN, grupo do governo francês que estudava OVNIs, disse que o chão foi apertado por umas quatro toneladas e aquecido, e que a alfafa em volta tinha menos clorofila.", Z.p_marca, dict(som='ANÁLISE...')),
   ("Mas os céticos lembram: a marca ficava num caminho por onde passava carro, e o relatório da polícia disse que parecia marca de pneu.", Z.p_pneu, dict(balao='Foi pneu!')),
   ("Disco voador ou marca de pneu? Comenta aí o que você acha.", lambda: Z.varanda('sorriso', braco=True), {}),
  ]),
})

# ======================= CAUSOS BRASILEIROS (animação 3D) =======================
import cenas_br as Y
ABRE = lambda: Z.varanda('fechada')
FECHA = lambda: Z.varanda('fechada', braco=True)
A0 = dict(lente=1.0); A9 = dict(cam='afasta', lente=1.0)
CAUSOS.update({
 'varginha': dict(
  titulo='O ET DE VARGINHA', caso='CASO VARGINHA', onde='VARGINHA (MG) · BRASIL', ano='1996', cor=(120, 220, 120),
  fontes=['g1 Sul de Minas, 20/01/2026: "ET de Varginha, 30 anos: o que se sabe e o que nunca foi explicado"', 'Wikipedia (inglês): "Varginha UFO incident"'],
  falas=[
   ("Hoje o causo é o mais famoso do Brasil: o ET de Varginha, em Minas Gerais, em janeiro de 1996.", ABRE, A0),
   ("Na tarde de 20 de janeiro, três jovens passavam por um terreno baldio da cidade.", Y.va_meninas, dict(cam='lado')),
   ("Perto de um muro, viram uma criatura agachada: pele escura e oleosa, cabeça grande com três calombos, e olhos vermelhos.", Y.va_criatura, dict(som='ZZ', cam='aproxima')),
   ("Elas saíram correndo e contaram pra mãe que tinham visto o diabo.", Y.va_fuga, dict(tremor=True, cam='parado')),
   ("Nos dias seguintes, moradores viram caminhões do Exército e bombeiros pela cidade. E o boato se espalhou: tinham capturado um ET.", Y.va_militares, dict(cam='lado')),
   ("Mas o inquérito do Exército concluiu que as jovens viram um morador, conhecido como Mudinho, sujo de lama e agachado perto do muro.", Y.va_inquerito, dict(cam='aproxima')),
   ("Trinta anos depois, o caso ainda divide opiniões. E Varginha ganhou até uma caixa d'água em forma de disco voador.", Y.va_cidade, dict(cam='sobe')),
   ("E você? Acha que era ET ou o Mudinho? Comenta aí.", FECHA, A9),
  ]),
 'noiteovnis': dict(
  titulo='A NOITE OFICIAL DOS OVNIS', caso='NOITE OFICIAL DOS OVNIS', onde='SP, RJ, MG E GO · BRASIL', ano='1986', cor=(120, 180, 255),
  fontes=['g1 Vale do Paraíba, 19/05/2026: "Noite dos OVNIs: caso que mobilizou caças da FAB completa 40 anos sem explicação"', 'g1, 13/02/2023: "Brasil já teve mais de 700 registros oficiais de objetos voadores não identificados"'],
  falas=[
   ("Hoje o causo é a Noite Oficial dos OVNIs, quando a Força Aérea mandou caças atrás de luzes no céu.", ABRE, A0),
   ("Foi em 19 de maio de 1986. O operador da torre do aeroporto de São José dos Campos viu pontos de luz que mudavam de cor.", Y.no_torre, dict(cam='aproxima')),
   ("O engenheiro Ozires Silva, presidente da Petrobras, pilotava um avião e foi olhar de perto. Ele contou que as luzes acompanharam a aeronave.", Y.no_ozires, dict(cam='parado', som='ZZ')),
   ("Os radares da defesa aérea passaram a registrar sinais sem identificação. Foram pelo menos vinte e um objetos.", Y.no_radar, dict(cam='aproxima')),
   ("A FAB mandou cinco caças. Os objetos mudavam de posição muito rápido, e nenhum caça conseguiu alcançar.", Y.no_cacas, dict(cam='lado', tremor=True)),
   ("Dias depois, o ministro da Aeronáutica disse aos jornalistas: tecnicamente, não temos explicação.", Y.no_coletiva, dict(cam='aproxima', flash=True)),
   ("E um relatório, divulgado só em 2009, diz que os objetos eram sólidos e refletiam, de certa forma, inteligência.", Y.no_documento, dict(cam='aproxima')),
   ("Quarenta anos depois, o caso segue sem explicação. O que você acha que era? Comenta aí.", FECHA, A9),
  ]),
 'colares': dict(
  titulo='O CHUPA-CHUPA DE COLARES', caso='OPERAÇÃO PRATO', onde='COLARES (PA) · BRASIL', ano='1977', cor=(255, 170, 80),
  fontes=['g1 Pará, 27/07/2026: "Expedição ufológica atrai turistas e resgata histórias sobre os mistérios de Colares"', 'g1, 25/09/2024: podcast "Operação Prato"'],
  falas=[
   ("Hoje o causo vem do Pará: o Chupa-Chupa de Colares, que virou até operação da Força Aérea.", ABRE, A0),
   ("Em 1977, moradores de Colares e de cidades vizinhas começaram a ver luzes estranhas cruzando o céu, de noite.", Y.co_vila, dict(cam='aproxima')),
   ("Muita gente contou que foi atingida por feixes de luz, e disse ter ficado com queimaduras e pequenas lesões.", Y.co_feixe, dict(flash=True, som='ZZ', cam='lado')),
   ("O povo apelidou o fenômeno de Chupa-Chupa, e o medo tomou conta da região.", Y.co_medo, dict(cam='aproxima')),
   ("Aí a Força Aérea montou a Operação Prato. Militares foram até lá e fizeram relatórios, fotos e desenhos.", Y.co_militares, dict(cam='lado')),
   ("Décadas depois, parte desse material foi liberada pelo Arquivo Nacional. Mas a investigação nunca chegou a uma conclusão.", Y.co_arquivo, dict(cam='aproxima')),
   ("Hoje, uma expedição leva turistas pelas praias e ruas onde tudo aconteceu.", Y.co_turismo, dict(cam='lado')),
   ("E aí? O que eram as luzes de Colares? Comenta aí.", FECHA, A9),
  ]),
 'morenao': dict(
  titulo='OVNI NO ESTÁDIO MORENÃO', caso='CASO MORENÃO', onde='CAMPO GRANDE (MS) · BRASIL', ano='1982', cor=(255, 120, 120),
  fontes=['g1 MS, 03/06/2026: "Como o maior avistamento coletivo de OVNIs do Brasil assustou 23 mil pessoas e virou lenda no futebol"'],
  falas=[
   ("Hoje o causo aconteceu no meio de um jogo de futebol, com vinte e três mil pessoas olhando.", ABRE, A0),
   ("Foi em 6 de março de 1982, no estádio Morenão, em Campo Grande. O Operário jogava contra o Vasco.", Y.mo_estadio, dict(cam='lado')),
   ("O Operário vencia por dois a zero quando, de repente...", Y.mo_gol, dict(cam='lado')),
   ("...luzes coloridas apareceram e ficaram paradas em cima do gramado por uns cinco segundos. Depois sumiram.", Y.mo_luzes, dict(flash=True, som='ZZ', cam='sobe')),
   ("O ex-jogador Cocada contou: era algo fora do comum, mas não fazia nenhum barulho.", Y.mo_jogador, dict(cam='aproxima')),
   ("Quem estava fora do estádio disse que viu só um clarão e ouviu um zumbido.", Y.mo_fora, dict(flash=True, som='ZZ', cam='aproxima')),
   ("Ninguém tirou foto. Mesmo assim, virou manchete na época, e hoje é lenda do futebol de Mato Grosso do Sul.", Y.mo_dia, dict(cam='lado')),
   ("Você estava lá, ou conhece alguém que viu? Comenta aí.", FECHA, A9),
  ]),
 'campolargo': dict(
  titulo='AS LUZES DA CHÁCARA', caso='CASO CAMPO LARGO', onde='CAMPO LARGO (PR) · BRASIL', ano='2026', cor=(180, 140, 255),
  fontes=['g1 Paraná, 02/06/2026: "Influencer filma luzes estranhas da varanda de casa e levanta suspeita de OVNIs no Paraná; FAB diz que não registrou objeto"'],
  falas=[
   ("Hoje o causo é recente: aconteceu em 2026, numa chácara no Paraná, e viralizou na internet.", ABRE, A0),
   ("Mayk Leão mora sozinho numa chácara em Campo Largo, perto de Curitiba, com 280 animais. Num domingo, os bichos amanheceram agitados.", Y.cl_bichos, dict(som='MUUU', cam='lado')),
   ("Ele pegou um arco e flechas e foi ver se era uma onça.", Y.cl_arco, dict(cam='aproxima', anda=(0, 3.0))),
   ("Na divisa da propriedade, achou a cerca elétrica derrubada. E ouviu na mata uns sons metálicos estranhos.", Y.cl_cerca, dict(som='ZZ', cam='aproxima')),
   ("Da varanda, filmou luzes atípicas. Os vídeos viralizaram, e os seguidores pularam de 46 mil pra 600 mil.", Y.cl_luzes, dict(cam='aproxima')),
   ("Mas a FAB disse, em nota, que não registrou nenhum objeto desconhecido na região.", Y.cl_fab, dict(cam='lado')),
   ("E aí, você acredita no Mayk? Comenta aí.", FECHA, A9),
  ]),
 'bichara': dict(
  titulo='O SOLDADO DE TRÊS CORAÇÕES', caso='CASO GERALDO BICHARA', onde='TRÊS CORAÇÕES (MG) · BRASIL', ano='1962', cor=(255, 160, 60),
  fontes=['g1 Sul de Minas, 23/01/2026: "Muito antes do ET: relatos de abdução e aparições de OVNIs reforçam tradição ufológica no Sul de MG"'],
  falas=[
   ("Hoje o causo é de um soldado em Três Corações, Minas Gerais, em 1962.", ABRE, A0),
   ("Geraldo Bichara servia no Exército. Na madrugada de 26 de agosto, fazia a guarda do paiol de munições do quartel.", Y.bi_guarda, dict(cam='aproxima')),
   ("De repente, a luz da cidade inteira acabou. E surgiu em cima dele uma luz azul muito forte.", Y.bi_apagao, dict(flash=True, som='ZZ', cam='sobe')),
   ("Ele contou que tentou atirar, correr e gritar, mas ficou imóvel, como se estivesse dentro de um bloco de gelo.", Y.bi_paralisado, dict(tremor=True, cam='aproxima')),
   ("Disse que viu uma escada descer, e que dois seres o levaram à força pra dentro da nave.", Y.bi_escada, dict(cam='lado')),
   ("Lá dentro, viu três seres de macacão cor de abóbora. Quando acordou, estava de volta, cambaleando, no mesmo lugar.", Y.bi_dentro, dict(flash=True, cam='aproxima')),
   ("Geraldo virou barbeiro em Varginha, e contou essa história por décadas.", Y.bi_barbearia, dict(cam='aproxima')),
   ("Será que foi verdade? Comenta aí o que você acha.", FECHA, A9),
  ]),
 'mascaras': dict(
  titulo='AS MÁSCARAS DE CHUMBO', caso='CASO DAS MÁSCARAS DE CHUMBO', onde='NITERÓI (RJ) · BRASIL', ano='1966', cor=(170, 170, 190),
  fontes=['Wikipedia (inglês): "Lead masks case"'],
  falas=[
   ("Hoje o causo é um dos mistérios mais estranhos do Brasil: as máscaras de chumbo, em Niterói, em 1966.", ABRE, A0),
   ("Em 20 de agosto, um menino soltava pipa no Morro do Vintém quando encontrou dois homens sem vida.", Y.ma_pipa, dict(cam='lado')),
   ("Eles estavam de terno, capa de chuva e máscaras de chumbo nos olhos. Não havia sinal de briga.", Y.ma_corpos, dict(cam='aproxima')),
   ("Num caderninho, um bilhete: dezesseis e trinta, estar no local determinado. Dezoito e trinta, ingerir cápsulas, proteger metais, aguardar sinal.", Y.ma_bilhete, dict(cam='aproxima')),
   ("Eram dois técnicos de eletrônica de Campos dos Goytacazes. A garçonete de um bar disse que um deles estava muito nervoso e olhava o relógio toda hora.", Y.ma_bar, dict(cam='aproxima')),
   ("A autópsia demorou demais, e a causa da morte nunca foi descoberta.", Y.ma_policia, dict(cam='lado')),
   ("Uma teoria diz que eles tentavam fazer contato com extraterrestres, e usaram as máscaras pra proteger os olhos de uma luz forte.", Y.ma_teoria, dict(cam='aproxima')),
   ("Até hoje ninguém sabe o que aconteceu. Qual é a sua teoria? Comenta aí.", FECHA, A9),
  ]),
 'trenzinho': dict(
  titulo='O TRENZINHO DE LUZES', caso='CASO DO TRENZINHO DE LUZES', onde='NORTE DO PARANÁ · BRASIL', ano='2025', cor=(255, 230, 120),
  fontes=['g1 Norte e Noroeste, 22/12/2025: "Trenzinho de luzes no céu é visto por moradores do Paraná; entenda o que era"'],
  falas=[
   ("Hoje o causo tem final explicado: o trenzinho de luzes que apareceu no céu do Paraná, em dezembro de 2025.", ABRE, A0),
   ("Moradores de Jacarezinho, Terra Boa e Altônia viram uma fileira de pontos de luz atravessando o céu.", Y.tr_festa, dict(cam='lado')),
   ("Uma professora de física que estava numa confraternização disse que parecia um trenó de Natal.", Y.tr_fila, dict(cam='parado')),
   ("Mas o astrônomo Miguel Moreno, de Londrina, explicou: eram satélites da Starlink, de internet.", Y.tr_explica, dict(cam='aproxima')),
   ("Vinte e sete satélites tinham sido lançados juntos, a uns trezentos quilômetros de altura. Nos primeiros dias, eles passam em fila.", Y.tr_orbita, dict(cam='lado')),
   ("Depois, ligam os motores, se afastam uns dos outros e sobem até uns quinhentos e cinquenta quilômetros. Aí o trenzinho some.", Y.tr_sobem, dict(cam='afasta')),
   ("Então, se você vir um trenzinho de luzes no céu, já sabe! Você já viu um? Comenta aí.", FECHA, A9),
  ]),
})
