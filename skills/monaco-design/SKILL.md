---
name: monaco-design
description: Design visual (cores, ícones e status) dos sites e sistemas da Mônaco Bomboniere, com folha clara sobre fundo vinho e o coração da marca. Use SEMPRE que o pedido for criar, melhorar, modernizar ou revisar o visual de uma tela da Mônaco, como ERP, dashboard, login, relatório, formulário, tabela, site ou landing page, e também quando falarem em cores, paleta, tema, gradiente, contraste, ícone, status, etiqueta de situação, "tela cansativa", "muito vermelho", "muito amarelo", "agressivo", "feio", "deixar mais bonito", "aprimorar o design" ou "cara de IA". Dispare mesmo que a pessoa não cite cor ou ícone. Não use para back-end, SQL ou regra de negócio sem mudança de tela, nem para marcas de outros clientes.
---

# Design da Mônaco

Quem pede ajuda aqui costuma ser desenvolvedor, não designer. Decida as cores por ele, aplique e explique cada escolha em uma frase simples. Não devolva um cardápio de paletas.

O problema a resolver: o sistema fica aberto o dia inteiro, e vermelho forte com amarelo forte lado a lado disputam atenção sem parar. No cartaz isso vende. Na tela de trabalho isso cansa, e ainda esconde os alertas de verdade, porque tudo já parece alerta.

**A ideia central: a Mônaco é reconhecida pelo vermelho no lugar certo, não pela quantidade de vermelho.** O vinho, que é o próprio vermelho escurecido, fica por baixo de tudo; uma folha clara e lisa fica por cima, onde os dados respiram; vermelho cheio só na ação principal.

Se a skill `ir-alem-sites` estiver disponível e a tarefa for um site, use-a para layout, tipografia e movimento. Em assunto de cor, vale esta.

## Arquivos
- `assets/tokens.css`: a paleta pronta, com contraste conferido. Copie para o projeto; não invente tons novos.
- `assets/exemplo-sistema.html` e `assets/exemplo-entrada.html`: onde cada cor entra. Leia o que for parecido com a tarefa antes de mexer. São referência de cor, não modelo de layout a copiar.
- `assets/fundo-coracao.webp` (suave, para o sistema), `assets/fundo-coracao-luz.webp` (mais luz, para login e site) e `assets/grao.png`: as camadas do fundo vinho.
- `assets/logo-monaco.png`: logo vermelha, fundo transparente. Sobre vinho ou vermelho, use-a toda branca.
- `assets/icones-monaco.svg`: 125 ícones em um arquivo, chamados pelo nome.
- `references/icones.md`: nomes de todos os ícones por assunto. Leia antes de escolher um ícone.
- `references/adaptar.md`: leia se o projeto usa Tailwind, Bootstrap ou é desktop.
- `scripts/checa_cores.py`: mede contraste, quantidade de cor forte e cores soltas no código.

## Como trabalhar
1. **Veja a tela atual.** Abra o arquivo e tire um print, ou peça um. Descubra qual das três situações da tabela abaixo é o caso.
2. **Ache a ação principal.** Qual é a única coisa que a pessoa mais faz nessa tela? Só ela ganha botão vermelho cheio.
3. **Diga o plano em poucas linhas**: o que deixa de ser vermelho ou amarelo e o que entra no lugar. Se o pedido já for claro, aplique em seguida.
4. **Ligue os tokens e troque as cores pelos papéis** (`var(--acao)`, `var(--fundo)`). Preserve comportamento, textos, ids e classes usados por script: o pedido é visual.
5. **Arrume o que a cor não resolve.** Muitas vezes a cor forte está ali só para separar blocos. Tirando a cor, separe com espaço, alinhamento e peso de fonte.
6. **Confira** (seção final) e mostre antes e depois.

## Quanto de cor cabe

| Situação | Vermelho forte, até | Amarelo forte, até | Gradiente |
|---|---|---|---|
| `sistema`: tela de uso diário | 6% da tela | 1% | não |
| `entrada`: login, boas-vindas | 50% | 2% | pode ser protagonista |
| `site`: página pública, campanha | 40% | 5% | um momento forte na página |

São tetos, não metas. Uma tela de sistema boa costuma ficar perto de 1%.

## Onde cada cor entra

| Elemento | Use | Evite, e por quê |
|---|---|---|
| Folha de trabalho | `--fundo` | branco puro em tudo (ofusca); bege, creme ou rosado (tinge os dados) |
| Menu lateral | sem fundo próprio: deixa ver o vinho de trás; logo branca, texto em `--menu-texto` | vermelho vivo: fica no canto do olho o dia inteiro |
| Item ativo do menu | `--menu-ativo` com filete de 3px em `--menu-filete` | vermelho cheio, que é só do botão principal |
| Linha ou item selecionado no centro | `--selecao-fundo` com `--selecao-texto` | amarelo cheio |
| Botão principal | `--acao` com `--sobre-acao`, um por tela | `#d64545` com letra branca: dá 4,38:1, abaixo do mínimo de 4,5 |
| Outros botões | fundo branco, `--borda-campo` | amarelo como "segunda cor de botão" |
| Cabeçalho de tabela | `--superficie-2`, `--texto-suave` | faixa vermelha ou amarela: pesa mais que os dados |
| Número em destaque | `--texto`, com tamanho e peso | valor em vermelho: dinheiro em vermelho parece prejuízo |
| Texto | `--texto`, `--texto-suave` | preto puro; texto corrido em vermelho |
| Foco do teclado | `--foco` (petróleo) | vermelho, que parece campo com erro |

### A folha sobre o vinho
É a assinatura visual do sistema e está pronta em `assets/exemplo-sistema.html`. A profundidade vem da estrutura: atrás, o vinho em gradiente liso com o coração gigante cortado; na frente, a folha lisa.
- **Duas intensidades.** Suave no sistema (`--grad-vinho` com `fundo-coracao.webp`). Com mais luz só no login e no site (`--grad-vinho-luz` com `fundo-coracao-luz.webp`): ela chama mais atenção e o texto do menu perde leitura se passar por cima do coração.
- **Liso, não granulado.** A elegância vem do gradiente sem emenda e da borda do coração, que começa nítida e se dissolve. O `grao.png` é invisível a olho nu e só evita faixas no gradiente escuro. Use-o em `128px` e não aumente a força.
- **O fundo nunca passa para baixo dos dados.** Luz e coração só aparecem no vinho.
- **Um coração gigante por tela**, cortado pela borda, tom sobre tom, no pé do menu. Não repita em padrão.
- **Moldura de 12px** no topo, à direita e embaixo. A folha rola; o menu e o fundo ficam parados.
- **Sem movimento no fundo.** Animar cansa e pesa em computador simples.
- **No celular** a moldura sai e o vinho fica só no topo.

### Cantos
Pequenos e em escala, pelas variáveis: folha `--raio-folha` (8px), bloco `--raio-bloco` (6px), botão e campo `--raio-controle` (4px), etiqueta `--raio-etiqueta` (3px). Canto grande e igual em tudo é o que mais denuncia tela pronta. Não use formato de pílula, e não aumente estes valores para "suavizar": a curva grande da tela é a do coração.

### O amarelo
`#fdb348` é da marca e continua no mascote, nos selos, no símbolo e nas campanhas. Nas telas ele não vira componente. Quando alguém pedir "um contraste para o vermelho", siga esta ordem:
1. Espaço vazio e cinza quente em volta. O vermelho já contrasta com isso.
2. Vinho (`--vinho-900`), para estrutura e profundidade.
3. Pêssego (`--destaque-fundo`), o mesmo calor com menos saturação, em login, site e tela vazia.
4. Petróleo (`--petroleo-500`), o oposto do vermelho, em informação, foco e segunda série de gráfico. Sempre em pouca área.

### Vermelho da marca e vermelho de erro
Numa marca vermelha, erro não pode depender só da cor. Diferencie pela forma:
- Erro sempre traz ícone e texto que diz o que houve e o que fazer, em `--problema-texto` sobre `--problema-fundo`. O tom é puxado para o alaranjado de propósito.
- Botão cheio vermelho é sempre a ação principal. Excluir ou cancelar é botão de contorno com `--problema-texto`, e o verbo aparece escrito ("Excluir pedido").
- Na janela de confirmação da exclusão, o botão cheio pode ser o de excluir, porque ali ele é a ação principal.

### Situações
Suave por padrão. Cor cheia só quando algo travou e alguém precisa agir agora: se toda linha grita, a que importa some.

| Situação | Cores | Exemplos |
|---|---|---|
| Terminou bem | `--concluido-*`, cinza com ícone verde | Entregue, Pago |
| Espera alguém | `--pendente-*` | A separar, Aguardando |
| Andando | `--andamento-*` | Em rota, Em separação |
| Deu problema | `--problema-*`, a única com contorno | Nota rejeitada, Devolvido |
| Parado, agir agora | `--parado-*`, cor cheia | Entrega bloqueada |

Toda etiqueta tem ícone, texto e cor, porque nem todos distinguem as cores. Se a situação do sistema não estiver na tabela, encaixe-a pela pergunta "alguém precisa fazer algo?" e avise qual foi a escolha.

### Ícones
- **Sem coração** (trabalho): menu, botão, tabela, aviso. De 16 a 24px, na cor do texto ao lado.
- **Com coração** (marca): login, resumo do dia, fidelidade, tela vazia. A partir de 32px e no máximo um ou dois por tela, senão deixa de ser especial.
- Um ícone, um significado em todo o sistema. Não misture com outra biblioteca. Se faltar, pegue do Tabler Icons, que tem o mesmo traço.
- Botão só com ícone precisa de `aria-label`. Ícone ao lado de texto leva `aria-hidden="true"`.
- Nunca redesenhe nem deforme o coração.
```html
<svg width="20" height="20" aria-hidden="true"><use href="/icones-monaco.svg#nota-fiscal"/></svg>
```

### Gradiente
Gradiente bonito anda entre vizinhos. Vermelho direto para amarelo passa por laranja saturado e traz de volta a agressividade.
- `--grad-marca`: vermelho fundo até o vermelho da logo. Faixa de site, e-mail. Texto branco por cima só grande (24px ou mais); texto menor vai na parte escura ou fora dele.
- `--grad-doce`: rosado para pêssego. Bloco de destaque no site ou tela vazia.

No máximo um por tela, e nenhum nas telas de trabalho diário. Nunca atrás de tabela, formulário ou texto longo, nem em botão, texto ou borda: ali ele vira enfeite e dá a "cara de IA". Sem manchas desfocadas nem brilho colorido.

### Gráficos
Uma série: `--marca`. Para comparar com o período anterior: atual em `--marca`, anterior em `--cinza-300`. Mais séries, nesta ordem: `--vermelho-500`, `--petroleo-500`, `--pessego-300`, `--vinho-900`, `--cinza-400`. Passou de cinco, agrupe em "Outros". Escreva o nome junto da série, porque nem todos distinguem as cores.

## Acabamento que anda junto com a cor
- Uma sombra por nível: `--sombra-folha` na folha, `--sombra` nos blocos. Bloco com sombra não leva borda.
- Espaço antes de linha: separe grupos com respiro, não com caixa dentro de caixa.
- Números alinhados à direita com `font-variant-numeric: tabular-nums`.
- Botão e campo com 44px de altura no toque. Sistema denso, só com mouse, pode descer a 36px.
- Estados completos: normal, sob o mouse, foco, desabilitado, carregando, vazio e erro.
- Mantenha a fonte do projeto, a menos que peçam outra.

## Conferir antes de entregar
Rode a partir da pasta desta skill e corrija o que reprovar:
```
python3 scripts/checa_cores.py tokens <tokens.css do projeto>
python3 scripts/checa_cores.py tela <print.png> --tipo sistema
python3 scripts/checa_cores.py codigo <pasta ou arquivo alterado>
```
O `tela` pede um print do tamanho real da janela (1280 de largura e também 390). Foto de produto e mascote contam na medida: se só eles estouraram o teto, diga isso e siga. O `codigo` acusa também cores antigas que não são da tarefa; corrija as da tela em questão e só relate o resto.

Depois olhe o print e responda:
- Apertando os olhos, o que salta é a ação principal?
- Ainda se reconhece a Mônaco sem ler o nome? Se não, falta o vinho no menu ou o vermelho no botão principal, não no fundo.
- Dá para achar a linha com problema em dois segundos?

Se não conseguiu tirar print ou rodar o script, diga isso. Não declare que passou.

Entregue com: arquivos alterados, antes e depois, e duas ou três frases com o porquê, para o desenvolvedor aprender e acertar a próxima sozinho.
