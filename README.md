# Challenger de Cripto · slides da oficina

Finance ESPM. Oficina de certificado on-chain (ERC-721 + EIP-5192) na Sepolia.

Site estático, sem build no deploy: abrir `index.html`.

## Teclas

| tecla | ação |
|---|---|
| → espaço Enter | próximo item / slide |
| ← | volta |
| N | notas do apresentador |
| F | tela cheia |
| Ctrl/Cmd + P | salvar PDF (um slide por página, tudo revelado) |

`#/12` na URL abre direto no slide 12.

## Editar

Os slides ficam em `project/slides/<id>.html`; a ordem, em `project/deck.json`. Depois de editar:

```
python3 tools/build.py
```

Isso regera o `index.html`. Commitar os dois.

## Material

`material/` guarda os arquivos que os slides de `execucao.html` pedem para usar: `prompt-projeto.txt` (prompt do projeto inteiro, para colar no Claude ou no ChatGPT), `certificado.json` (template do passo A2, com `<CID_DA_ARTE>`), `prompt.txt` (prompt do passo C1) e `Certificado.sol` (contrato de referência do passo C2, já testado na Sepolia). A página `material.html` mostra os quatro com botão Copiar e link para baixar. Endereço: https://messias-olivindo.github.io/challenger-cripto-slides/material.html

Se mudar um arquivo de `material/`, atualize também o `<pre>` correspondente em `material.html`.

## Deploy

Qualquer hospedagem estática serve (Vercel, Netlify, GitHub Pages): raiz do repo, sem comando de build.
