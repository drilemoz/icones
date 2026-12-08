# Uai Glass 1.0.4
Pacote de ícones Android independente, AL Sistemas. Identificador `alsistemas.uaiglass`, versionCode 5, SDK 36, minSdk 23. 60 ícones (20 essenciais, 20 de comunicação e 20 do Google) em estilo vidro inspirado na Apple, sem vínculo com a Apple.

## Gerar APK
O workflow usa o sdkmanager pré-instalado no runner Ubuntu, aceita as licenças e instala explicitamente platform-tools, Android 36 e build-tools 36.0.0. Não solicita o pacote legado `tools`.
Envie o conteúdo desta pasta para um repositório GitHub. Em Actions, selecione **Gerar APK**, Run workflow. O artefato `UaiGlass-APK` contém o APK debug instalável. Localmente, com JDK 17, Gradle 8.13 e SDK 36: `gradle :app:assembleDebug`. O projeto não inclui wrapper nem chaves privadas. Para configurar a release assinada, leia [RELEASE.md](RELEASE.md). Para atualizações distribuídas, use uma chave de assinatura própria persistente; os APKs debug de diferentes runners podem ter assinaturas diferentes.

## Usar
Instale o APK. Abra Uai Glass para explorar, pesquisar e visualizar os ícones. No launcher compatível, procure Aparência > Pacote de ícones > Uai Glass. A associação automática usa nomes de componentes candidatos; depende da versão instalada do app e do launcher. O calendário possui 31 variantes dinâmicas e um fallback neutro; o relógio permanece estático. O Uai Sentinela não foi alterado nem testado nesta entrega; deve ler o formato appfilter e oferecer seleção de pacote. O seletor ADW/Nova foi implementado em caráter inicial, mas exige teste real. A aplicação global é responsabilidade do launcher, não deste aplicativo.

## Arte
19 ícones essenciais e a arte original do calendário foram inicialmente recortados da grade gerada nesta conversa, com máscara de cantos e fundo externo transparente, redimensionadas para 512 × 512 (não são originais nativas nessa resolução). A arte deverá ser revisada visualmente em tela real.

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
