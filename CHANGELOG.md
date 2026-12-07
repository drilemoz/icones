# Changelog
## 1.0.3 (4)
- Acrescenta 20 ícones de comunicação e redes sociais (40 no catálogo), criados por código SVG.
- Calendário com fallback neutro, 31 variantes numeradas e mapeamento dinâmico convencional.
- Prévia da data local no catálogo; pesquisa por categoria.
- Gmail com associação própria; mantém demais associações e acrescenta candidatos.
- Mantém SDK 36, minSdk 23 e workflow. Build e testes reais pendentes.

## 1.0.2 (3)
- Corrige erro NewApi de windowLightNavigationBar com tema específico para API 27+.
- Preserva minSdk 23 e SDK 36; barra escura em APIs antigas.
- Exporta relatórios Lint em sucesso ou falha, mantendo a verificação obrigatória.
- Mantém 20 ícones e 48 associações; expansão adiada até validar compilação.
- Validação estrutural local; build e Lint reais pendentes.

## 1.0.1 (2)
- Corrige falha do GitHub Actions ao solicitar o pacote legado `tools` por meio de android-actions/setup-android@v3.
- Usa o sdkmanager disponível no runner, com verificação de licenças, plataforma 36 e build-tools.
- Preserva os 20 ícones e 48 associações; expansão adiada para a próxima versão.
- Compilação e lint ainda dependem de execução real do workflow.

## 1.0.0 (1)
- Estrutura inicial Android nativa, sem dependências de execução externas.
- 20 ícones, pesquisa, prévia e instruções de aplicação.
- Mapeamento appfilter, catálogo drawable e descoberta de pacotes convencionais.
- Workflow de APK debug e validação estrutural.
- Pendentes: compilação, instalação, testes Nova/Uai Sentinela, seleção manual e expansão de cobertura.
