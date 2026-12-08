# Uai Glass 1.0.25
Pacote de ícones Android independente, AL Sistemas. Identificador `alsistemas.uaiglass`, versionCode 26, SDK 36, minSdk 23. 384 ícones em estilo vidro inspirado na Apple, sem vínculo com a Apple.

## Gerar APK
O workflow usa o sdkmanager pré-instalado no runner Ubuntu, aceita as licenças e instala explicitamente platform-tools, Android 36 e build-tools 36.0.0. Não solicita o pacote legado `tools`.
Envie o conteúdo desta pasta para um repositório GitHub. Em Actions, selecione **Gerar APK**, Run workflow. Na branch padrão, a release pública contém o único APK assinado e update.json. O Actions não publica APK como artefato; somente relatórios Lint. Gerar Release reutiliza o mesmo workflow e os mesmos quatro secrets. Sem secrets válidos, o build falha sem distribuir APK debug. Localmente, com JDK 17, Gradle 8.13 e SDK 36, `gradle :app:assembleRelease` gera o APK não assinado; use `bash scripts/sign-apk.sh` com os secrets no ambiente. `assembleDebug` é apenas para desenvolvimento local e não é compatível com a assinatura de distribuição. O projeto não inclui wrapper nem chaves privadas. Consulte [RELEASE.md](RELEASE.md).

## Usar
Instale o APK. Abra Uai Glass para explorar, pesquisar e visualizar os ícones. No launcher compatível, procure Aparência > Pacote de ícones > Uai Glass. A associação automática usa nomes de componentes candidatos; depende da versão instalada do app e do launcher. O calendário possui 31 variantes dinâmicas e um fallback neutro; o relógio permanece estático. O Uai Sentinela não foi alterado nem testado nesta entrega; deve ler o formato appfilter e oferecer seleção de pacote. O seletor ADW/Nova foi implementado em caráter inicial, mas exige teste real. A aplicação global é responsabilidade do launcher, não deste aplicativo.

## Arte
Os 19 essenciais originalmente recortados da grade inicial foram substituídos por desenhos vetoriais na 1.0.13. O calendário, suas 31 datas e 12 apps populares também receberam redesenho. PNGs RGBA 512 × 512 renderizados a 1024 px e reduzidos com Lanczos. Na 1.0.14, mais 43 ícones foram refinados, totalizando 75 de 223 itens do catálogo. Nesta segunda rodada, 180 ícones e todas as 31 datas foram preservados byte a byte. Na 1.0.15, mais 40 itens foram refinados, totalizando 115/223. Na 1.0.16, mais 40 itens foram redesenhados, totalizando 155/223.

## Validação
`python3 scripts/validate.py` verifica a estrutura e a consistência de PNG, XML e catálogo. A compilação Android e os testes em aparelhos dependem do workflow; não realizados neste ambiente.

## Correção 1.0.2
Atributo de navegação clara restrito a `values-v27`; Android 6.0 a 8.0 recebe barra escura por padrão. O workflow mantém o Lint obrigatório e exporta seu relatório mesmo quando a compilação falha. A versão 1.0.1 chegou a assembleDebug no GitHub, mas falhou em lintDebug (1 erro e 31 avisos); a nova execução ainda é necessária.

## Rodada 2 e calendário dinâmico
20 novos ícones são desenhados em código SVG e exportados como PNG RGBA 512×512; fontes em `artwork/round2` e gerador `scripts/generate_round2.py` (Python, CairoSVG e Pillow, apenas para regeneração). O Gmail recebeu associação própria, sem duplicar a associação do e-mail genérico. Os nomes de componentes são candidatos, sujeitos a teste nos aparelhos. O calendário foi redesenhado, com fallback sem número e 31 recursos `glass_calendar_day_1` até `_31`. A prévia do catálogo usa a data local e confere a mudança de dia a cada 30 segundos enquanto a Activity está visível. A seleção manual retorna o recurso estático; a aplicação automática dinâmica depende do launcher.

### Integração Uai Sentinela
Ler `<calendar component="ComponentInfo{...}" prefix="glass_calendar_day_"/>` em appfilter.xml, priorizar a variante dinâmica em relação ao item estático, resolver o drawable de prefixo + dia local (1–31) nos recursos do APK externo. Atualizar cache/ícones na home e gaveta ao voltar ao launcher, na virada de dia e após alterações de data ou fuso. Usar fallback estático se o recurso não existir. Formato: https://github.com/teslacoil/Example_NovaTheme/blob/master/DynamicCalendarIconAPI.md. O código do Uai Sentinela não está nesta entrega.

## Rodada 3 e atualizações
20 novos ícones vetoriais em artwork/round3, regeneráveis com scripts/generate_round3.py. 106 associações candidatas. Central Atualizações com download automático opcional, Wi-Fi, progresso, velocidade, cancelamento, nova tentativa e instalação explícita. Consulte RELEASE.md para os quatro secrets e publicação.

## Rodada 4 — tela inicial e bancos
27 novos ícones desenhados por código (SVG e PNG 512 × 512) em artwork/round4, regeneráveis por scripts/generate_round4.py. Sete da tela inicial (ALStudio, File Manager +, Galeria do Google, ChatGPT, AliExpress, GitHub Manager e Flow) e vinte financeiros. Drive e YouTube Studio já tinham arte e receberam candidatos adicionais de atividade. O componente real de cada app não pode ser confirmado pelo print; ALStudio e GitHub Manager têm candidatos não verificados; Flow pode ser um atalho web ou WebAPK, sem componente fixo conhecido, e tem seleção manual.

Abra **Diagnóstico de ícones** e copie o relatório se alguma associação não funcionar: ele lista atividades de launcher visíveis, distingue correspondência exata, pacote conhecido com atividade diferente e ausência de mapeamento. O relatório é local, não é transmitido automaticamente e revela os nomes dos apps instalados; compartilhe apenas as linhas relevantes. O diagnóstico não garante que o launcher esteja usando o tema, pois o cache e a seleção de ícones são responsabilidade dele. O catálogo usa miniaturas decodificadas em resolução reduzida, sem mudar os PNGs disponibilizados aos launchers.

## Rodada 5 — música e entretenimento
20 ícones novos em `artwork/round5`, regeneráveis com `python3 scripts/generate_round5.py`. YouTube Music e VLC agora usam ícones dedicados em vez dos genéricos. Os componentes novos são candidatos não confirmados em aparelho, inclusive Uai Music; use o diagnóstico ou seleção manual se necessário.

## Rodada 6 — ferramentas e produtividade
20 novos ícones em `artwork/round6`, regeneráveis com `python3 scripts/generate_round6.py`. Total: 127 ícones, 201 associações candidatas. Os componentes são candidatos não verificados em aparelho; consulte o diagnóstico local ou use seleção manual. GitHub e GitHub Manager têm recursos separados.

## Rodada 7 — compras e serviços e atualizador
20 novos ícones em `artwork/round7`, regeneráveis com `python3 scripts/generate_round7.py`. Total 147 ícones e 221 associações candidatas, não verificadas em aparelho. Atualizador com cartões, preferências agrupadas, engrenagem, ações contextuais, porcentagem destacada, link para releases e cópia local de diagnóstico. HTTP 404 explica a necessidade de release pública com update.json e APK; não contorna ausência de release. Em 07/12/2026, a página pública de releases de drilemoz/icones não apresentava releases. Execute Gerar Release (não Gerar APK).

## Correção 1.0.9 — assinatura unificada
Ambos os workflows usam assembleRelease, lintRelease e o mesmo script de assinatura. O atualizador compara os certificados antes de abrir o instalador. A migração de uma instalação debug antiga para a chave permanente pode exigir uma última desinstalação; não existe migração automática sem a chave anterior. Mantidos os 147 ícones; rodada de jogos adiada para priorizar a correção.

## Rodada 8 — jogos e plataformas
20 novos ícones programáticos em `artwork/round8`, regeneráveis com `python3 scripts/generate_round8.py`. Total: 167 ícones, 240 associações candidatas. Epic Games tem seleção manual, sem atividade de launcher confirmada; demais componentes são candidatos e devem ser conferidos no diagnóstico. Arte estilizada, não oficial. Ambos os workflows e a assinatura unificada permanecem inalterados.

## Rodada 9 — aplicativos brasileiros
20 ícones programáticos em `artwork/round9`, regeneráveis com `python3 scripts/generate_round9.py`. Total: 187 ícones e 256 associações candidatas. Componentes de abertura não confirmados em aparelho; Cemig, Copasa, Poupatempo e ENEM disponíveis para seleção manual, sem mapeamento automático nesta rodada. Arte estilizada, não oficial. Mantidos os recursos e associações anteriores, os 31 dias do calendário, o atualizador e a assinatura unificada. Build Android, Lint e instalação pendentes.

## Rodada 10 — diagnóstico real e AL Sistemas
36 novos ícones programáticos (SVG em artwork/round10, PNG 512 × 512), 65 novas associações em relação à 1.0.11, total 321. Todos os 101 componentes do diagnóstico da 1.0.9 foram conferidos no catálogo e possuem correspondência exata na nova versão, inclusive as atividades distintas do pacote Motorola compartilhado. Reaproveitados ícones de clima, arquivos e música onde adequado. A cobertura do catálogo não comprova aplicação pelo launcher; atualize o pacote, reaplique o tema e confira o diagnóstico. Preservados os 187 ícones, calendário, atualizador, assinatura e workflows. Regeneração: `python3 scripts/generate_round10.py`. Build Android e testes de instalação pendentes.

## Refinamento visual 1.0.13
32 ícones do catálogo e 31 variantes de data redesenhados por código, com silhueta contínua, brilho difuso, símbolos maiores e contrastes revistos. Fontes finais em `artwork/refined_v1`, gerador `python3 scripts/refine_round1.py`. Execute o refinamento após os geradores históricos caso precise regenerar os recursos afetados. O catálogo, nomes de drawables, 321 associações e workflows não mudaram. Não é arte oficial das marcas. Prévia local em tamanho de launcher conferida; compilação, Lint e aplicação em dispositivo pendentes.

## Refinamento visual 1.0.14
43 ícones existentes redesenhados: 18 Google, 11 comunicação, 6 tela inicial, 5 AL Sistemas, Uai Music, Gemini e Assistente Google. O renderizador comum `scripts/glass_refine.py` é usado pelos dois refinamentos. Execute `python3 scripts/refine_round1.py` e `python3 scripts/refine_round2.py` após geradores históricos, nessa ordem. Fontes finais em `artwork/refined_v2`. 223 ícones, 321 associações e 31 variantes de data mantidas; 75 itens refinados acumulados. Prévia comparativa em 66 px inspecionada; PNGs decodificados e consistência XML validada. Build, Lint e instalação em dispositivo pendentes.

## Refinamento visual 1.0.15
40 ícones existentes (20 bancos/pagamentos, Binance e 19 de música/entretenimento). Uai Music já foi refinado na rodada anterior. Fontes finais em `artwork/refined_v3`, regeneração com `python3 scripts/refine_round3.py` após refinamentos 1 e 2. Mantidos 223 itens, 321 associações, 31 datas, Java, workflows e 183 PNGs do catálogo sem alterações. Arte estilizada, não oficial. Build, Lint e testes em dispositivo pendentes.

## Refinamento visual 1.0.16
40 ícones de produtividade, ferramentas, compras e serviços redesenhados com `scripts/refine_round4.py` e fontes em `artwork/refined_v4`. Execute após os refinamentos anteriores. PNGs RGBA de 512 px renderizados a 1024 px e reduzidos com Lanczos. 155 itens distintos refinados; 68 aguardam revisão. Os outros 183 ícones, 31 datas, 321 associações, Java e workflows estão idênticos à 1.0.15. Prévia em 66 px inspecionada; validação estrutural e decodificação PNG realizadas. Compilação, Lint e teste no aparelho pendentes. Arte estilizada, não oficial.

## Refinamento visual 1.0.17
40 recursos de jogos e aplicativos brasileiros refinados com `scripts/refine_round5.py` e fontes `artwork/refined_v5`. Vinte pictogramas redesenhados; os demais mantêm seus desenhos principais com base uniforme, sombra duplicada removida e ajustes de legibilidade. Execute após os refinamentos 1–4. 195 de 223 itens revisados; 28 restantes. Sem mudança de associações, calendário ou assinatura. Build e Lint pendentes.

## Refinamento visual 1.0.18
Últimos 28 ícones revisados: 20 pictogramas redesenhados, oito preservados com acabamento unificado. `python3 scripts/refine_round6.py` após refinamentos 1–5; fontes `artwork/refined_v6`. Todos os 223 itens do catálogo possuem fontes refinadas. 321 associações, 31 datas e assinatura preservadas. Validação estrutural, decodificação PNG e comparação a 66 px realizadas; build Android, Lint e testes reais pendentes.

## Expansão 1.0.19
30 novos ícones, total de 253 de uma meta de 500. 13 novos itens com candidatos de componente (15 associações adicionais líquidas); outros 17 disponíveis para seleção manual quando o launcher suporta. Firefox agora tem desenho dedicado e recebe a associação genérica anterior. Arte estilizada não oficial, SVG em artwork/round11, regeneração com `python3 scripts/generate_round11.py`. Componentes candidatos não foram confirmados em aparelho. Fontes públicas históricas consultadas: https://gist.github.com/pascalwhoop/b4acf2ff9f22187d40990380c3be6308 e https://gist.github.com/TBog/b0cbf78c34d11fd8bab99f1ae230f4de.

## Expansão 1.0.20
30 ícones novos: 10 Samsung, 6 Xiaomi e 14 utilitários Android. Total 283 ícones e 353 associações candidatas. Quatro mapeamentos anteriores de Notes, Meus Arquivos, Galeria e Segurança Xiaomi migraram para desenhos dedicados; 14 novos itens disponíveis para seleção manual, 16 com candidatos não testados em aparelho. Fontes em `artwork/round12`, regeneração idempotente com `python3 scripts/generate_round12.py` após a rodada 11. Componentes históricos consultados: https://gist.github.com/pascalwhoop/b4acf2ff9f22187d40990380c3be6308. Arte estilizada, não oficial. Todos os PNGs anteriores e calendário preservados. Build/Lint e aplicação real pendentes.

## Expansão 1.0.21
30 novos ícones: energia solar (9), eletrônica e ciência (7), casa inteligente (8), telecomunicações (3) e desenvolvimento (3). Total de 313 ícones e 357 associações candidatas. Home Assistant (duas variantes), phyphox e Acode têm componentes candidatos baseados em fontes públicas; 27 itens inicialmente disponíveis para seleção manual. Arte estilizada não oficial; fontes em artwork/round13 e regeneração com python3 scripts/generate_round13.py após a rodada 12. Todos os PNGs anteriores e as 31 datas preservados. Build/Lint e testes reais pendentes.

Fontes dos candidatos: https://github.com/home-assistant/android/blob/main/app/src/main/AndroidManifest.xml ; https://contributors.home-assistant.io/companion/android/flavors-and-targets/ ; https://github.com/phyphox/phyphox-android/blob/master/app/src/main/AndroidManifest.xml ; https://github.com/Acode-Foundation/Acode/security/advisories/GHSA-x24x-425w-326q .

## 1.0.22 (23) — publicação automática e rodada 14
- 30 novos ícones de transporte/viagens (15), meteorologia (7) e navegação/outdoor (8). 343 no catálogo, 357 associações candidatas preservadas. Os novos ficam disponíveis para seleção manual até confirmação dos componentes.
- Gerar APK mantém build, Lint e assinatura, gera update.json e, na branch padrão, publica a release automaticamente em job separado com contents: write. Gerar Release continua disponível manualmente; ambos usam scripts/publish-release.sh e a mesma chave. Publicação por rascunho, envio dos dois assets, publicação e verificação pública do par SHA-256/tamanho. Não sobrescreve releases publicadas; rascunho do mesmo commit pode ser retomado. Release mais antiga não substitui a mais recente. O endpoint permanece compatível com o app 1.0.19.
- Fonte padrão local drilemoz/icones; mensagem de 404 atualizada. Sem novas credenciais. SDK 36 e minSdk 23 preservados. Build/Lint/publicação real e aplicação no aparelho pendentes.

## 1.0.23 (24) — APK único e limpeza de bordas
- 30 novos ícones (15 educação/leitura, 9 saúde/bem-estar, 6 produtividade/arquivos), total 373. Seleção manual até confirmar componentes; 357 associações existentes preservadas.
- Removido contorno externo branco dos 343 ícones existentes e das 31 variantes de calendário; renderização dos 404 recursos de catálogo/data com alfa por área e RGB transparente limpo. Mantidos os símbolos e a silhueta. Fontes atuais atualizadas; `python3 scripts/generate_round15.py` e `python3 scripts/remove_outer_rim.py` permitem regeneração.
- Gerar APK publica o único APK assinado na release da branch padrão (com update.json); não envia APK como artifact. Apenas relatório Lint permanece como artifact. Gerar Release reutiliza o mesmo workflow e os mesmos secrets. Fora da branch padrão não distribui APK. Artefatos históricos não são apagados. Não modifica GitHub Manager nem o launcher; caso ainda haja borda, conferir máscara/cache do launcher.
- Validação estática local concluída; build Android, Lint e publicação real pendentes.

## 1.0.24 (25) — Cobertura do diagnóstico local
- 11 novos ícones próprios no estilo Glass: bilibili, Business Suite, Dragons, ElevenLabs, FlightAware, Kwai Lite, Meta AI, Nova Launcher, Nova Launcher Prime, Uai Flow e Yoosee. Total: 384 itens e 31 variantes de calendário.
- Acrescentadas 13 associações exatas fornecidas pelo diagnóstico 1.0.23: 11 novos ícones e dois mapeamentos para Magalu e PicPay. Total: 370 associações. Preservadas as 357 anteriores e os 405 PNGs anteriores (incluindo ícone do aplicativo) byte a byte.
- Cobertura esperada do relatório: 115/115, considerando as 102 correspondências já relatadas e as 13 corrigidas. Confirmar com novo diagnóstico no aparelho.
- Fontes em `artwork/round16`; regenerar com `python3 scripts/generate_round16.py`. A validação inclui fixture de regressão dos 13 componentes. SDK 36, pacote, assinatura e workflows inalterados; build/Lint e teste no aparelho pendentes.

## 1.0.25 (26) — Diagnóstico organizado
- Nova tela de diagnóstico com contadores de componentes exatos, atividades diferentes e sem associação, filtro de situação e pesquisa por nome/pacote.
- A lista inicia nas pendências quando existem; caso contrário, exibe as correspondências exatas. Exibe apenas nome e situação. Toque no item para detalhes técnicos e cópia individual.
- Copiar pendências exporta somente componentes ausentes e parciais, independentemente do filtro/busca, com contadores gerais. Copiar tudo exporta o relatório completo agrupado. Dados continuam locais, sem telemetria.
- `DiagnosticReport` separa classificação, filtros e exportação da UI. `bash scripts/test-diagnostics.sh` testa a lógica com JDK 17 e é executado no CI antes da compilação.
- Preservados 384 ícones, 370 associações, 31 variantes do calendário, pacote, SDK 36, atualizador e scripts de assinatura/publicação. Testes Android/visual no aparelho pendentes.
