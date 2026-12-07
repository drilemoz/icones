# Uai Glass 1.0.2
Pacote de ícones Android independente, AL Sistemas. Identificador `alsistemas.uaiglass`, versionCode 3, SDK 36, minSdk 23. Primeira rodada: 20 ícones essenciais em estilo vidro inspirado na Apple, sem vínculo com a Apple.

## Gerar APK
O workflow usa o sdkmanager pré-instalado no runner Ubuntu, aceita as licenças e instala explicitamente platform-tools, Android 36 e build-tools 36.0.0. Não solicita o pacote legado `tools`.
Envie o conteúdo desta pasta para um repositório GitHub. Em Actions, selecione **Gerar APK**, Run workflow. O artefato `UaiGlass-APK` contém o APK debug instalável. Localmente, com JDK 17, Gradle 8.13 e SDK 36: `gradle :app:assembleDebug`. O projeto não inclui wrapper nem chaves de publicação. Para atualizações distribuídas, use uma chave de assinatura própria persistente; os APKs debug de diferentes runners podem ter assinaturas diferentes.

## Usar
Instale o APK. Abra Uai Glass para explorar, pesquisar e visualizar os ícones. No launcher compatível, procure Aparência > Pacote de ícones > Uai Glass. A associação automática usa nomes de componentes candidatos; depende da versão instalada do app e do launcher. O calendário e relógio são estáticos. O Uai Sentinela não foi alterado nem testado nesta entrega; deve ler o formato appfilter e oferecer seleção de pacote. O seletor ADW/Nova foi implementado em caráter inicial, mas exige teste real. A aplicação global é responsabilidade do launcher, não deste aplicativo.

## Arte
20 imagens recortadas da grade gerada nesta conversa, com máscara de cantos e fundo externo transparente, redimensionadas para 512 × 512 (não são originais nativas nessa resolução). A arte deverá ser revisada visualmente em tela real.

## Validação
`python3 scripts/validate.py` verifica a estrutura e a consistência de PNG, XML e catálogo. A compilação Android e os testes em aparelhos dependem do workflow; não realizados neste ambiente.

## Correção 1.0.2
Atributo de navegação clara restrito a `values-v27`; Android 6.0 a 8.0 recebe barra escura por padrão. O workflow mantém o Lint obrigatório e exporta seu relatório mesmo quando a compilação falha. A versão 1.0.1 chegou a assembleDebug no GitHub, mas falhou em lintDebug (1 erro e 31 avisos); a nova execução ainda é necessária.
