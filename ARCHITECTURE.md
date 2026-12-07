# Arquitetura
- `MainActivity`: catálogo, pesquisa, prévia e resposta inicial a seletores.
- `assets/catalog.json`: rótulos e componentes candidatos.
- `res/drawable-nodpi`: PNGs individuais 512×512.
- `assets` e `res/xml`: appfilter e drawable compatíveis com o formato convencional de icon packs.
- `scripts/validate.py`: validação de consistência sem SDK.
- Não utiliza internet, permissões especiais ou telemetria.

- CI: sdkmanager pré-instalado no runner, instalação explícita do SDK 36 e Gradle 8.13.
