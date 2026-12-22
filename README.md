# Design do sistema Mônaco

Cores, ícones e regras visuais para os sites e sistemas da Mônaco Bomboniere, prontos para usar no código e com o Claude.

## Tela recomendada: folha sobre o vinho

![Tela recomendada](imagens/tela-recomendada.png)

## A ideia em cinco linhas
- **Vinho por baixo de tudo**, que é o vermelho da marca escurecido, em gradiente liso, com o coração gigante que começa nítido e se dissolve.
- **Folha clara e lisa por cima**, para os dados aparecerem. O fundo nunca passa para baixo deles.
- **Cantos pequenos e em escala**: 8px na folha, 6px nos blocos, 4px em botões e campos, 3px nas etiquetas.
- **Vermelho cheio só no botão principal**, um por tela.
- **Situações em tom suave**, com ícone e texto. Cor cheia só quando algo travou.

## Nina, a assistente de IA
Personalidade, aparência e regras de uso em [`nina/`](nina/README.md).

<img src="nina/imagens/1-cristal-lancamento.jpg" width="240" alt="Nina no lançamento"> <img src="nina/imagens/3-bala-de-goma.jpg" width="240" alt="Nina depois do lançamento">

## Login, com mais luz

![Tela de login](imagens/login.png)

## Outras opções estudadas
Servem de consulta. **Para construir, use a recomendada.**

| Uma curva só | Borda de forminha |
|---|---|
| ![Uma curva só](imagens/opcoes/uma-curva-so.png) | ![Borda de forminha](imagens/opcoes/borda-de-forminha.png) |
| Um canto grande só e menu ligado à folha | Borda inspirada no papel de brigadeiro. Boa para cupom, recibo, login e site |

## O que tem aqui

| Pasta | Conteúdo |
|---|---|
| `skills/monaco-design/` | A skill do Claude: regras, paleta, telas de exemplo e verificador |
| `skills/monaco-design/assets/exemplo-sistema.html` | A tela recomendada em HTML, para abrir e copiar |
| `skills/monaco-design/assets/tokens.css` | Cores, cantos e sombras, em variáveis CSS |
| `icones/` | 125 ícones em SVG, separados e em arquivo único |
| `imagens/` | Telas e catálogo para consulta |
| `nina/` | Identidade da Nina, a assistente de IA |

## Instalar a skill

**No Claude Code**, dentro do projeto do sistema:
```bash
git clone https://github.com/WesleyRickAraujo/monaco-design.git /tmp/monaco-design
mkdir -p .claude/skills
cp -r /tmp/monaco-design/skills/monaco-design .claude/skills/
```
**No aplicativo do Claude:** baixe `monaco-design.skill` e envie em Configurações, na área de skills, se a sua conta permitir.

Depois é só pedir, por exemplo: "melhore o visual da tela de estoque".

## Usar sem o Claude
1. Copie `tokens.css`, `grao.png`, `fundo-coracao.webp` (e `fundo-coracao-luz.webp`, para o login; todos em `skills/monaco-design/assets/`) e `icones/icones-monaco.svg` para o projeto.
2. Use as variáveis pelo papel (`var(--acao)`, `var(--menu-fundo)`), nunca a cor solta.
3. Chame os ícones pelo nome:
```html
<svg width="20" height="20" aria-hidden="true"><use href="/icones-monaco.svg#nota-fiscal"/></svg>
```
Para Tailwind, Bootstrap ou programa desktop, veja `skills/monaco-design/references/adaptar.md`.

## Conferir uma tela
```bash
pip install pillow
python3 skills/monaco-design/scripts/checa_cores.py tela print.png --tipo sistema
python3 skills/monaco-design/scripts/checa_cores.py codigo src/
```
O primeiro mede quanto vermelho e amarelo fortes há na tela. O segundo acha cores escritas fora das variáveis.

## Ícones
![Catálogo de ícones](imagens/catalogo-de-icones.png)

Com coração: momentos da marca, a partir de 32px. Sem coração: menus, botões, tabelas e avisos, de 16 a 24px.

## Direitos
A logo e o coração pertencem à Mônaco Bomboniere e não podem ser usados em projetos de terceiros. Os ícones gerais são do [Tabler Icons](https://tabler.io/icons), licença MIT (`icones/LICENCA-tabler.txt`). Os dados das telas são fictícios.
