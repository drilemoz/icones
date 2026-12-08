# Arquitetura
- `MainActivity`: catálogo, pesquisa, prévia e resposta inicial a seletores.
- `assets/catalog.json`: rótulos e componentes candidatos.
- `res/drawable-nodpi`: PNGs individuais 512×512.
- `assets` e `res/xml`: appfilter e drawable compatíveis com o formato convencional de icon packs.
- `scripts/validate.py`: validação de consistência sem SDK.
- Sem telemetria. Internet usada exclusivamente para consultar/baixar atualizações de release quando solicitado ou ativado; permissão de instalação de APK para atualização explícita.

- CI: sdkmanager pré-instalado no runner, instalação explícita do SDK 36 e Gradle 8.13.

- Temas: BaseAppTheme em values e sobreposição AppTheme em values-v27; flags de navegação clara protegidas por API.
- CI: relatório Lint exportado mesmo após falha, para diagnóstico.

- Rodada 2: fontes SVG e gerador Python em artwork/round2 e scripts/generate_round2.py; PNGs prontos no APK.
- Calendário dinâmico: prefixo em catalog.json e appfilter.xml, 31 drawables auxiliares fora do catálogo, fallback estático. A Activity resolve a data local; o launcher controla a atualização da home.

- UpdateCenter: consulta release pública via HTTPS, DownloadManager persistente, amostragem de velocidade e SHA-256/identidade do pacote antes de abrir o instalador Android. Sem token embutido.
- CI release manual: assinatura persistente via quatro secrets, metadados e publicação de tag; Gerar APK usa a mesma compilação release e o mesmo script de assinatura; apenas a publicação é exclusiva de Gerar Release.

- Rodada 4: SVGs em artwork/round4; diagnóstico local via ACTION_MAIN/CATEGORY_LAUNCHER, visibilidade limitada a atividades lançáveis; comparação de componentes e pacote, sem transmissão. Miniaturas amostradas via BitmapFactory para reduzir memória.

- Rodada 5: fontes SVG em artwork/round5, gerador idempotente, migração das associações genéricas para os ícones dedicados de YouTube Music e VLC.

- Rodada 6: fontes SVG em artwork/round6 e gerador idempotente scripts/generate_round6.py; associações candidatas sincronizadas nos XMLs e catálogo.

- Rodada 7: fontes SVG em artwork/round7, gerador idempotente e catálogo sincronizado. UpdateCenter preserva DownloadManager e verificação de APK; UI de cartões com ações por estado, diagnóstico local e navegação para página pública de releases. Consulta malsucedida invalida metadados armazenados quando não existe download ativo.

- CI 1.0.9: `scripts/sign-apk.sh` centraliza assinatura, alinhamento, verificação e limpeza do keystore temporário; ambos os workflows exigem os quatro secrets, sem fallback debug. UpdateCenter compara os certificados atuais da instalação e do APK antes de chamar o instalador.

- Rodada 8: SVGs e gerador em `artwork/round8` e `scripts/generate_round8.py`; recursos PNG e catálogo sincronizados. Epic Games sem mapeamento automático; diagnóstico local e seleção manual preservados.

- Rodada 9: fontes SVG e gerador `scripts/generate_round9.py`; 20 ícones brasileiros e 16 associações candidatas novas. Sem mudanças em Java ou CI.

- Rodada 10: `scripts/generate_round10.py` gera 36 SVG/PNG e aplica componentes exatos observados, incluindo atividades múltiplas de um mesmo pacote. Mapeamentos anteriores preservados; 101 componentes conferidos no catálogo.

- Refinamento 1.0.13: `artwork/refined_v1` e `scripts/refine_round1.py` sobrescrevem somente os recursos visuais de 32 itens e 31 datas, mantendo os identificadores e os mapeamentos. Arte renderizada em 1024 px e reduzida para 512 px. Executar após geradores históricos.

- Refinamento 1.0.14: `scripts/glass_refine.py` centraliza o renderizador dos dois refinamentos; `scripts/refine_round2.py` e `artwork/refined_v2` redesenham 43 ícones sem mudar catálogo, mapeamentos ou Java.

- Refinamento 1.0.15: `scripts/refine_round3.py` usa `glass_refine.py` e grava 40 SVGs em `artwork/refined_v3` e PNGs correspondentes. Não altera metadados ou associações.

- Refinamento 1.0.16: `scripts/refine_round4.py` usa o renderizador comum `glass_refine.py`; 40 SVGs em `artwork/refined_v4`. Recursos identificados pelos mesmos nomes, sem modificar catálogo ou mapeamentos.

- Refinamento 1.0.17: `scripts/refine_round5.py` reutiliza `glass_refine.py` e fontes históricas das rodadas 8 e 9 sem executar seus geradores de catálogo. 40 fontes em `artwork/refined_v5`; identificadores intactos.

- Refinamento 1.0.18: `scripts/refine_round6.py` calcula a diferença entre o catálogo e fontes refinadas anteriores, usa `glass_refine.py` e preserva os pictogramas históricos de oito itens. 28 novas fontes em `artwork/refined_v6`; 223/223 itens revisados.

- Expansão 1.0.19: scripts/generate_round11.py reutiliza glass_refine.py; 30 SVGs em artwork/round11, sincroniza catálogo e XML. Apenas Firefox migra de mapeamento anterior. Refinamento 6 usa escopo fixo dos 28 ícones originais.

- Expansão 1.0.20: `scripts/generate_round12.py`, `artwork/round12`, renderizador glass_refine e atualização sincronizada de catálogo/XML. Quatro componentes OEM migram para novos desenhos dedicados. Sem alterações no atualizador ou assinatura.

- Expansão 1.0.21: 30 novos ícones: energia solar (9), eletrônica e ciência (7), casa inteligente (8), telecomunicações (3) e desenvolvimento (3). Total de 313 ícones e 357 associações candidatas. Home Assistant (duas variantes), phyphox e Acode têm componentes candidatos baseados em fontes públicas; 27 itens inicialmente disponíveis para seleção manual. Arte estilizada não oficial; fontes em artwork/round13 e regeneração com python3 scripts/generate_round13.py após a rodada 12. Todos os PNGs anteriores e as 31 datas preservados. Build/Lint e testes reais pendentes.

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
