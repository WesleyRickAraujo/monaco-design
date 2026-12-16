# Ligar os tokens ao projeto

Copie `assets/tokens.css` para o projeto e carregue-o antes dos outros estilos. Mude o nome de uma variável só se houver conflito real.

## Tailwind 4
```css
@import "tailwindcss";
@import "./tokens.css";
@theme inline {
  --color-fundo: var(--fundo);
  --color-superficie: var(--superficie);
  --color-borda: var(--borda);
  --color-texto: var(--texto);
  --color-texto-suave: var(--texto-suave);
  --color-acao: var(--acao);
  --color-acao-hover: var(--acao-hover);
  --color-sobre-acao: var(--sobre-acao);
}
```
Uso: `bg-acao text-sobre-acao hover:bg-acao-hover`. Acrescente os demais papéis conforme usar. No Tailwind 3, declare as mesmas variáveis em `theme.extend.colors`.

## Bootstrap 5.3
O botão tem variáveis próprias, então trocar só `--bs-primary` não muda o `.btn-primary`.
```css
:root { --bs-body-bg: var(--fundo); --bs-body-color: var(--texto); --bs-border-color: var(--borda); }
.btn-primary {
  --bs-btn-bg: var(--acao); --bs-btn-border-color: var(--acao); --bs-btn-color: var(--sobre-acao);
  --bs-btn-hover-bg: var(--acao-hover); --bs-btn-hover-border-color: var(--acao-hover);
  --bs-btn-active-bg: var(--acao-hover); --bs-btn-active-border-color: var(--acao-hover);
  --bs-btn-disabled-bg: var(--cinza-200); --bs-btn-disabled-border-color: var(--cinza-200); --bs-btn-disabled-color: var(--cinza-500);
}
```
Faça o mesmo com `.btn-warning`, que costuma ser a origem do amarelo: quase sempre ele deve virar botão secundário.

## Desktop sem CSS (WinForms, WPF, relatórios)
Use os valores em hexadecimal de `tokens.css` e crie uma única classe ou ResourceDictionary com os nomes dos papéis (Acao, Fundo, Texto). Nunca escreva a cor dentro do formulário.
