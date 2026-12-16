# Ícones da Mônaco

125 ícones em SVG: 13 da marca, com o coração da logo, e 112 de uso geral.

- `svg/marca/`: usar a partir de 32 px.
- `svg/base/`: usar de 16 a 24 px.
- `icones-monaco.svg`: todos em um arquivo só, para chamar pelo nome.
- `catalogo.html`: abra no navegador para ver nomes e desenhos.

## Como usar
```html
<svg width="20" height="20" aria-hidden="true"><use href="icones-monaco.svg#nota-fiscal"/></svg>
```
O traço segue a cor do texto. A cor do coração é definida no CSS:
```css
:root { --icone-coracao: #d64545; }
```
Sem essa linha, o coração sai na mesma cor do traço, o que serve para fundo escuro.

O arquivo `icones-monaco.svg` precisa estar no mesmo endereço do sistema e ser aberto por um servidor, não direto da pasta.
Botão só com ícone precisa de `aria-label` com o nome da ação.

## Origem
Os ícones gerais e os contornos da maioria dos ícones da marca vêm do Tabler Icons 3.59 (licença MIT, em `LICENCA-tabler.txt`), que permite uso comercial. O coração vem da logo da Mônaco.
