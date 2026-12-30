// ===== DADOS DA CASA: troque aqui o que estiver com [COLOCAR] =====
const CASA = {
  ddd: '',                       // [COLOCAR] só os 2 números do DDD
  fone: '970155717',             // 9 7015-5717
  endereco: '[COLOCAR endereço]',
  horario: '[COLOCAR horário]',
  avaliacoes: [                  // [COLOCAR] só avaliações reais de clientes
    ['[COLOCAR avaliação real]', '[COLOCAR nome do cliente]'],
    ['[COLOCAR avaliação real]', '[COLOCAR nome do cliente]'],
    ['[COLOCAR avaliação real]', '[COLOCAR nome do cliente]'],
  ],
};
// nome, preço, imagem (pasta i), frase do cartaz, espelhar imagem
const TRAD = [
  ['X-Burguer', 11, 'simples', 'O clássico que abriu a sessão.'],
  ['X-Tudo', 13, 'tudo', 'Todo mundo em cena.'],
  ['X-Tudão', 16, 'tudao', 'A versão do diretor.'],
  ['X-Duplo', 19, 'duplo', 'A sequência que supera o original.'],
  ['Combo Completo', 20, 'combo', 'Sessão completa.'],
  ['Combo Burguer e Fritas', 17, 'bfritas', 'A dupla da noite.'],
];
const LINHA = [
  ['Salada', 14.99, 'salada', 'Leve no começo, forte no final.'],
  ['Arpoador', 15.99, 'bacon', 'Para aplaudir o pôr do sol.'],
  ['Leme', 18.99, 'cebola', 'Onde a praia começa.'],
  ['Ipanema', 20.99, 'especial', 'Bonito de qualquer ângulo.'],
  ['Copacabana', 22.99, 'tudo', 'A estrela do calçadão.', 1],
  ['Leblon', 24.99, 'bacon', 'Final de novela.', 1],
  ['Duplo', 26.99, 'duplo', 'Ação do início ao fim.', 1],
];
const COMBOS = [
  ['Combo Solteiro', 22.5, 'combo', 'Um herói, uma missão.', 1],
  ['Combo Casal', 43.99, 'casal', 'Romance com final feliz.'],
];
const ADIC = [['Blend 100g', 5], ['Queijo coalho', 4], ['Calabresa', 3.5], ['Cebola caramelizada', 3], ['Bacon', 2.5], ['Geleia de pimenta', 1.5], ['Ovo', 2], ['Porção de batata frita', 5]];
const BEB = [['Refri 350ml', 6], ['Refri 1L', 10]];
const MAIS_COMBO = 8;
// altura de cada camada no hambúrguer aberto (não mexer)
const ALT = [0.729, 0.663, 0.594, 0.555, 0.507, 0.459, 0.406, 0.358, 0.29];
