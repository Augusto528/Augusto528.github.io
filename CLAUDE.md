# Site do App UFES — guia rápido para o Claude

Site público (GitHub Pages) do app: página inicial, política de privacidade, histórico de versões e dados que o app baixa.

## O que tem aqui
- `index.html`, `privacidade.html`, `estilo.css` — páginas.
- `versoes.html` + `versoes.json` — histórico de versões. A cada release, acrescentar a ficha da versão em `versoes.json` (no mesmo PR do APK). Editar com `jq` ou trechos; o arquivo é grande, não releia inteiro.
- `apk/` — entrada de publicação: pôr `apk/ufes-vX.Y.Z.apk` + `apk/NOTAS.md` num PR. Ao juntar no main, `publicar-apk.yml` cria a release (o app procura atualização em releases/latest), apaga a release antiga e tira o APK da pasta.
- `cursos/` — um JSON por curso e PPC + `index.json`. Formato em `cursos/LEIA-ME.md`; `scripts/validar_cursos.py` valida no CI (`validar-cursos.yml`). São ~60 arquivos: abra só o do curso em questão.
- `.github/ISSUE_TEMPLATE/` — formulários de correção e pedido de curso.

## Regras
- Publicar APK só com aprovação do Augusto.
- Dados de cursos só de PPCs oficiais da UFES (link em `fonte`).
- A matriz de Eng. Elétrica também existe no código do app (Augusto528/app-ufes); mudar nos dois lugares.
