# Portfólio (Quarto + GitHub Pages)

## Estrutura

```
_quarto.yml               navbar, tema, freeze
index.qmd                 Início
about.qmd                 Sobre / CV (cv.pdf fica na raiz)
experiencia.qmd           Experiência e publicações
projetos.qmd              listagem com filtro por trilha (categories)
projetos/_modelo-projeto.qmd   modelo: copie para projetos/<nome>/index.qmd
projetos/*/index.qmd      um projeto por pasta
.github/workflows/publish.yml  publica no GitHub Pages a cada push
```

Links já apontam para `pedrossantos777`. Procure `SUPOSIÇÃO` nos arquivos para ver o que falta confirmar.

## Rodar localmente

1. Instale o [Quarto](https://quarto.org/docs/get-started/).
2. No R, na pasta do site: `renv::init()` e depois `renv::snapshot()` quando adicionar pacotes.
3. `quarto preview` abre o site no navegador.

## Publicar

1. Crie um repositório no GitHub (ex.: `portfolio`) e suba esta pasta na branch `main`.
2. Rode `quarto render` e faça commit da pasta `_freeze/` (o CI reaproveita esses resultados; ele também instala R, então funciona mesmo sem ela).
3. Rode uma vez `quarto publish gh-pages` no seu computador: cria a branch `gh-pages`.
4. Em **Settings > Pages**, escolha a branch `gh-pages`, pasta `/ (root)`.
5. Em **Settings > Actions > General**, deixe "Read and write permissions" ligado.

Depois disso, cada `git push` na `main` republica o site via Actions.
O endereço fica `https://pedrossantos777.github.io/portfolio/`.
Se usar outro nome de repositório, ajuste `site-url` e `repo-url` no `_quarto.yml`.

## Por projeto

- Código e dados em repositório próprio, com `renv.lock` e README que roda do zero.
- Só bases públicas (TSE, INEP, IBGE) ou simuladas.
- Opcional: arquive a versão final no Zenodo para ter um DOI.
