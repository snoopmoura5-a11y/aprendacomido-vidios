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
   ("Hoje o causo é brasileiro: o Caso Villas Boas, de Minas Gerais, em 1957. Um dos primeiros relatos de abdução do mundo.", lambda: Z.varanda('aberta'), {}),
   ("Antônio Villas Boas tinha vinte e três anos. Era agricultor em São Francisco de Sales e arava a terra de noite, pra fugir do calor.", Z.v_trator, dict(som='TRRRRR')),
   ("Na noite de 15 de outubro, ele viu uma estrela vermelha no céu. E ela começou a chegar cada vez mais perto.", Z.v_estrela, dict(flash=True)),
   ("Era uma nave em forma de ovo, com uma luz vermelha na frente e uma cúpula girando em cima. Ela desceu no campo e abriu três pernas.", Z.v_pouso, dict(som='VUUUMMM', tremor=True)),
   ("Ele tentou fugir no trator, mas o motor e os faróis apagaram.", Z.v_apagou, dict(som='TEC... TEC...')),
   ("Antônio contou que quatro seres de macacão cinza e capacete pegaram ele e levaram pra dentro da nave.", Z.v_seres, dict(balao='Me larga!', tremor=True)),
   ("Lá dentro, disse que viu símbolos vermelhos na parede, que tiraram sangue do queixo dele, e que só foi solto de madrugada.", Z.v_dentro, dict(flash=True)),
   ("Em 1958, o médico Olavo Fontes ouviu a história e registrou tudo. E Antônio, que depois virou advogado, manteve o relato até o fim da vida.", Z.v_medico, {}),
   ("Será que foi verdade? Comenta aí o que você acha.", lambda: Z.varanda('sorriso', braco=True), {}),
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
