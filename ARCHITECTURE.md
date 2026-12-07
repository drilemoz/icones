# Arquitetura
- `MainActivity`: catálogo, pesquisa, prévia e resposta inicial a seletores.
- `assets/catalog.json`: rótulos e componentes candidatos.
- `res/drawable-nodpi`: PNGs individuais 512×512.
- `assets` e `res/xml`: appfilter e drawable compatíveis com o formato convencional de icon packs.
- `scripts/validate.py`: validação de consistência sem SDK.
- Não utiliza internet, permissões especiais ou telemetria.

- CI: sdkmanager pré-instalado no runner, instalação explícita do SDK 36 e Gradle 8.13.

- Temas: BaseAppTheme em values e sobreposição AppTheme em values-v27; flags de navegação clara protegidas por API.
- CI: relatório Lint exportado mesmo após falha, para diagnóstico.

- Rodada 2: fontes SVG e gerador Python em artwork/round2 e scripts/generate_round2.py; PNGs prontos no APK.
- Calendário dinâmico: prefixo em catalog.json e appfilter.xml, 31 drawables auxiliares fora do catálogo, fallback estático. A Activity resolve a data local; o launcher controla a atualização da home.
