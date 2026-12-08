# Changelog
## 1.0.25 (26) — Diagnóstico organizado
- Nova tela de diagnóstico com contadores de componentes exatos, atividades diferentes e sem associação, filtro de situação e pesquisa por nome/pacote.
- A lista inicia nas pendências quando existem; caso contrário, exibe as correspondências exatas. Exibe apenas nome e situação. Toque no item para detalhes técnicos e cópia individual.
- Copiar pendências exporta somente componentes ausentes e parciais, independentemente do filtro/busca, com contadores gerais. Copiar tudo exporta o relatório completo agrupado. Dados continuam locais, sem telemetria.
- `DiagnosticReport` separa classificação, filtros e exportação da UI. `bash scripts/test-diagnostics.sh` testa a lógica com JDK 17 e é executado no CI antes da compilação.
- Preservados 384 ícones, 370 associações, 31 variantes do calendário, pacote, SDK 36, atualizador e scripts de assinatura/publicação. Testes Android/visual no aparelho pendentes.

## 1.0.24 (25) — Cobertura do diagnóstico local
- 11 novos ícones próprios no estilo Glass: bilibili, Business Suite, Dragons, ElevenLabs, FlightAware, Kwai Lite, Meta AI, Nova Launcher, Nova Launcher Prime, Uai Flow e Yoosee. Total: 384 itens e 31 variantes de calendário.
- Acrescentadas 13 associações exatas fornecidas pelo diagnóstico 1.0.23: 11 novos ícones e dois mapeamentos para Magalu e PicPay. Total: 370 associações. Preservadas as 357 anteriores e os 405 PNGs anteriores (incluindo ícone do aplicativo) byte a byte.
- Cobertura esperada do relatório: 115/115, considerando as 102 correspondências já relatadas e as 13 corrigidas. Confirmar com novo diagnóstico no aparelho.
- Fontes em `artwork/round16`; regenerar com `python3 scripts/generate_round16.py`. A validação inclui fixture de regressão dos 13 componentes. SDK 36, pacote, assinatura e workflows inalterados; build/Lint e teste no aparelho pendentes.

## 1.0.23 (24) — APK único e limpeza de bordas
- 30 novos ícones (15 educação/leitura, 9 saúde/bem-estar, 6 produtividade/arquivos), total 373. Seleção manual até confirmar componentes; 357 associações existentes preservadas.
- Removido contorno externo branco dos 343 ícones existentes e das 31 variantes de calendário; renderização dos 404 recursos de catálogo/data com alfa por área e RGB transparente limpo. Mantidos os símbolos e a silhueta. Fontes atuais atualizadas; `python3 scripts/generate_round15.py` e `python3 scripts/remove_outer_rim.py` permitem regeneração.
- Gerar APK publica o único APK assinado na release da branch padrão (com update.json); não envia APK como artifact. Apenas relatório Lint permanece como artifact. Gerar Release reutiliza o mesmo workflow e os mesmos secrets. Fora da branch padrão não distribui APK. Artefatos históricos não são apagados. Não modifica GitHub Manager nem o launcher; caso ainda haja borda, conferir máscara/cache do launcher.
- Validação estática local concluída; build Android, Lint e publicação real pendentes.

## 1.0.22 (23) — publicação automática e rodada 14
- 30 novos ícones de transporte/viagens (15), meteorologia (7) e navegação/outdoor (8). 343 no catálogo, 357 associações candidatas preservadas. Os novos ficam disponíveis para seleção manual até confirmação dos componentes.
- Gerar APK mantém build, Lint e assinatura, gera update.json e, na branch padrão, publica a release automaticamente em job separado com contents: write. Gerar Release continua disponível manualmente; ambos usam scripts/publish-release.sh e a mesma chave. Publicação por rascunho, envio dos dois assets, publicação e verificação pública do par SHA-256/tamanho. Não sobrescreve releases publicadas; rascunho do mesmo commit pode ser retomado. Release mais antiga não substitui a mais recente. O endpoint permanece compatível com o app 1.0.19.
- Fonte padrão local drilemoz/icones; mensagem de 404 atualizada. Sem novas credenciais. SDK 36 e minSdk 23 preservados. Build/Lint/publicação real e aplicação no aparelho pendentes.

## 1.0.21 (22)
- 30 novos ícones: energia solar (9), eletrônica e ciência (7), casa inteligente (8), telecomunicações (3) e desenvolvimento (3). Total de 313 ícones e 357 associações candidatas. Home Assistant (duas variantes), phyphox e Acode têm componentes candidatos baseados em fontes públicas; 27 itens inicialmente disponíveis para seleção manual. Arte estilizada não oficial; fontes em artwork/round13 e regeneração com python3 scripts/generate_round13.py após a rodada 12. Todos os PNGs anteriores e as 31 datas preservados. Build/Lint e testes reais pendentes.

## 1.0.20 (21)
- 30 novos ícones vetoriais: Samsung, Xiaomi e utilitários Android; 283 no catálogo.
- 353 associações candidatas; quatro associações genéricas migradas para desenhos dedicados.
- 16 novos itens com componentes candidatos, 14 para seleção manual.
- Preservados 253 PNGs anteriores, 31 variantes de data, Java e assinatura.
- Validação estrutural local; build/Lint e testes em aparelho pendentes.

## 1.0.19 (20)
- 30 novos ícones: navegadores, IA, foto/vídeo, atividades ao ar livre e utilitários; 253 no catálogo.
- 336 associações candidatas; migração de uma associação Firefox para o ícone dedicado.
- 17 novos itens sem componente confirmado, disponíveis para seleção manual em launcher compatível.
- Escopo histórico do refinamento 6 fixado para não depender do catálogo expandido.
- Preservados 223 PNGs anteriores, 31 datas, Java, assinatura e workflows.
- Build/Lint e testes no aparelho pendentes.

## 1.0.18 (19)
- Refinamento dos últimos 28 ícones; 223/223 revisados.
- 20 pictogramas redesenhados e oito com acabamento unificado.
- Preservados 195 ícones anteriores, 321 associações, 31 datas e workflows.
- Validação estrutural e visual local; build, Lint e testes no aparelho pendentes.

## 1.0.17 (18)
- Refinados 40 ícones de jogos e aplicativos brasileiros; acumulado 195/223.
- 20 pictogramas redesenhados e 20 com acabamento unificado; SVGs e PNGs de 512 px supersampled.
- Catálogo, associações, calendário, assinatura e workflows preservados.
- Build, Lint e testes no aparelho pendentes.

## 1.0.16 (17)
- Refinados 40 ícones de produtividade, ferramentas, compras e serviços; acumulado 155/223.
- Fontes SVG individuais e renderizador compartilhado; redução de 1024 para 512 px.
- Preservados os demais 183 ícones, calendário, 321 associações, Java, assinatura e workflows.
- Validação estrutural, decodificação PNG e prévia em 66 px conferidas; build/Lint e testes reais pendentes.

## 1.0.15 (16)
- Refinamento de 40 ícones existentes: 21 financeiros e 19 de música/entretenimento; total acumulado 115/223.
- Renderizador vetorial compartilhado, PNG RGBA 512 px supersampled a 1024 px.
- 183 outros ícones, calendário, catálogo, 321 associações, Java e workflows preservados.
- Validação estrutural e comparação visual; build, Lint e teste real pendentes.

## 1.0.14 (15)
- Refinamento de 43 ícones existentes, total acumulado de 75/223. Google, comunicação, tela inicial e AL Sistemas.
- Renderizador vetorial compartilhado, silhueta uniforme e contraste ajustado; 1024 px reduzidos a PNG RGBA 512 px.
- 180 ícones restantes, 31 datas, 321 associações, Java e workflows preservados byte a byte.
- Comparação visual em 66 px e validação estrutural realizadas; build, Lint e testes reais pendentes.

## 1.0.13 (14)
- Redesenho vetorial de 32 ícones existentes: 20 essenciais e 12 populares; 31 variantes de calendário igualmente refinadas.
- Renderização 1024 px com redução Lanczos a 512 px, contorno contínuo, brilho suave e melhor legibilidade.
- Catálogo de 223 ícones e 321 associações preservados; 191 ícones sem alteração.
- Validação estrutural e prévia em tamanho reduzido; build Android e testes reais pendentes.

## 1.0.12 (13)
- 36 novos ícones, 223 no catálogo, 321 associações totais.
- 65 novas associações exatas em relação à 1.0.11; cobertura dos 101 componentes do diagnóstico fornecido.
- Preservados os recursos anteriores, assinatura, atualizador e SDK 36.
- Validação estrutural local; build Android, Lint e teste no launcher pendentes.

## 1.0.11 (12)
- 20 ícones programáticos em `artwork/round9`, regeneráveis com `python3 scripts/generate_round9.py`. Total: 187 ícones e 256 associações candidatas. Componentes de abertura não confirmados em aparelho; Cemig, Copasa, Poupatempo e ENEM disponíveis para seleção manual, sem mapeamento automático nesta rodada. Arte estilizada, não oficial. Mantidos os recursos e associações anteriores, os 31 dias do calendário, o atualizador e a assinatura unificada. Build Android, Lint e instalação pendentes.

## 1.0.10 (11)
- 20 ícones de jogos e plataformas desenhados por código; total de 167 e 240 associações candidatas.
- Epic Games disponível para seleção manual; demais associações precisam de teste em aparelho.
- Preserva os 147 ícones anteriores, calendário, atualizador e assinatura unificada.
- Validação estrutural local; build Android, Lint e teste de atualização pendentes.

## 1.0.9 (10)
- Corrige assinatura incompatível entre Gerar APK e Gerar Release: ambos compilam release e assinam via script compartilhado.
- Diagnóstico de certificado incompatível antes de abrir o instalador.
- 147 ícones, 221 associações e calendário preservados; expansão adiada para priorizar a correção.
- Build Android e teste de atualização em dispositivo pendentes.

## 1.0.8 (9)
- 20 novos ícones de compras e serviços, total de 147; 221 associações candidatas.
- Central de atualizações reorganizada em cartões, ações contextuais, preferências, porcentagem destacada, link de releases e diagnóstico copiável.
- Mensagens específicas para HTTP 404/403/429; invalidação de metadados antigos após consulta malsucedida.
- SDK 36, assinatura, verificação de integridade, download persistente e workflows preservados.
- Validação estrutural; build, Lint e teste de interface em aparelho pendentes.

## 1.0.7 (8)
- 20 novos ícones de ferramentas e produtividade desenhados por código, total de 127; 201 associações candidatas.
- GitHub separado de GitHub Manager.
- Recursos anteriores, SDK 36, assinatura, atualizador e workflows preservados.
- Validação estrutural local; build, Lint e testes reais pendentes.

## 1.0.6 (7)
- 20 novos ícones programáticos de música e entretenimento, total de 107.
- YouTube Music e VLC passam a ter associação dedicada, sem duplicação de componentes.
- Atualizador, calendário, diagnóstico, SDK 36 e assinatura persistente preservados.
- Validação estrutural local; build e testes em aparelho pendentes.

## 1.0.5 (6)
- 27 novos ícones programáticos (7 da tela inicial e 20 financeiros), 87 no catálogo, 163 associações candidatas.
- Drive e YouTube Studio: candidatos adicionais de atividade. Flow disponível manualmente; componentes privados ainda não confirmados.
- Diagnóstico local com cópia de componentes instalados e correspondência exata ou por pacote; miniaturas reduzidas no catálogo.
- Calendário dinâmico, atualizador, assinatura persistente e SDK 36 preservados. Build, instalação e mapeamentos reais pendentes.

## 1.0.4 (5)
- 20 ícones Google desenhados por código; 60 ícones, 106 associações candidatas e 31 variantes de calendário.
- Central de atualizações com download opcional automático ao abrir, Wi-Fi, velocidade, progresso, cancelar, repetir e instalar após validação.
- Workflow manual Gerar Release com assinatura persistente, Lint, SHA-256 e publicação; documentação dos secrets.
- SDK 36 e minSdk 23 preservados. Compilação e testes em dispositivo pendentes.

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
