# Continuidade
Leia README, ARCHITECTURE e CHANGELOG. Preserve os recursos existentes, SDK 36, versão incremental e workflow. Nas próximas rodadas, adicione ícones PNG e mantenha catalog.json, appfilter.xml, drawable.xml e icon_pack.xml sincronizados. Não afirme compatibilidade sem teste. Execute scripts/validate.py e build/lint em ambiente com SDK. Priorize arte consistente e associações verificadas.

Preserve as 31 variantes de calendário, os elementos calendar do appfilter e a associação exclusiva de Gmail. Não conte variantes de data como ícones adicionais do catálogo.

Preserve UpdateCenter, RELEASE.md e metadados update.json; nunca inclua keystore ou secrets reais no código. Mantenha assinatura de release persistente e versionCode crescente.

Preserve o diagnóstico local; não confunda correspondência de pacote com correspondência exata e não invente o componente de atalhos web. Não inclua dados de apps instalados em telemetria.

Não voltar a distribuir assembleDebug em Gerar APK. Ambos os workflows devem chamar scripts/sign-apk.sh com os mesmos secrets. Preservar a verificação de certificados no atualizador.

Preserve os componentes confirmados na rodada 10; não substitua atividades distintas do pacote Motorola por uma associação única de pacote.

Preserve o refinamento 1.0.13 e aplique `scripts/refine_round1.py` após geradores históricos quando necessário. Não volte a usar recortes raster para os essenciais.

Preserve o refinamento 1.0.14: `scripts/glass_refine.py` é o renderizador comum. Execute os refinamentos 1 e 2, nessa ordem, após geradores históricos. Não alterar identificadores ou associações durante ajustes puramente visuais.

Preserve o refinamento 1.0.15; execute `scripts/refine_round3.py` depois dos refinamentos 1 e 2. São 115 itens distintos refinados até aqui.

Preserve o refinamento 1.0.16; execute `scripts/refine_round4.py` após os refinamentos 1–3. São 155 itens distintos refinados. Próxima rodada: jogos e apps brasileiros.

Preserve o refinamento 1.0.17; execute `scripts/refine_round5.py` após os refinamentos 1–4. São 195 itens distintos revisados. Próxima rodada: 28 restantes, identificados pela diferença entre o catálogo e as fontes refined_v1–v5.

Preserve o refinamento 1.0.18; execute `scripts/refine_round6.py` após os refinamentos 1–5. Todos os 223 ícones possuem fontes refinadas. Não confundir cobertura visual com compatibilidade real do launcher.

Expansão 1.0.19: preserve os 253 ícones e 336 associações candidatas. Execute generate_round11.py após os geradores e refinamentos históricos. Não invente atividades sem confirmação; seleção manual para itens não mapeados.

Expansão 1.0.20: preserve 283 ícones e 353 associações candidatas. Execute generate_round12.py após generate_round11.py. Preserve a migração dos quatro componentes OEM, mantenha seleção manual sem inventar atividades.

Expansão 1.0.21: 30 novos ícones: energia solar (9), eletrônica e ciência (7), casa inteligente (8), telecomunicações (3) e desenvolvimento (3). Total de 313 ícones e 357 associações candidatas. Home Assistant (duas variantes), phyphox e Acode têm componentes candidatos baseados em fontes públicas; 27 itens inicialmente disponíveis para seleção manual. Arte estilizada não oficial; fontes em artwork/round13 e regeneração com python3 scripts/generate_round13.py após a rodada 12. Todos os PNGs anteriores e as 31 datas preservados. Build/Lint e testes reais pendentes.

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
