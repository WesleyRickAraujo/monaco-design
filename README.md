# Design do sistema Mônaco

Cores, ícones e regras visuais para os sites e sistemas da Mônaco Bomboniere, prontos para usar no código e com o Claude.

![Tela recomendada](imagens/tela-recomendada.png)

## A ideia em quatro linhas
- **Menu em vinho**, que é o vermelho da marca escurecido.
- **Centro neutro**, para os dados aparecerem.
- **Vermelho cheio só no botão principal**, um por tela.
- **Situações em tom suave**, com ícone e texto. Cor cheia só quando algo travou.

## O que tem aqui

| Pasta | Conteúdo |
|---|---|
| `skills/monaco-design/` | A skill do Claude: regras, paleta, telas de exemplo e verificador |
| `skills/monaco-design/assets/tokens.css` | Todas as cores, em variáveis CSS |
| `icones/` | 125 ícones em SVG, separados e em arquivo único |
| `imagens/` | Telas e catálogo para consulta |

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
1. Copie `tokens.css` e `icones/icones-monaco.svg` para o projeto.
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
