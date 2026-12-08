# Publicação e atualizações — Uai Glass

## Chave persistente (uma única vez)
Se você já tem uma chave de release, reutilize-a. Não gere outra. Se você só usou APKs debug, será necessário desinstalar a versão debug antes de instalar a primeira release assinada com uma nova chave; isso elimina os dados locais do app. Releases posteriores devem usar sempre a mesma chave.

Em Linux, macOS ou Termux com Java/keytool, OpenSSL e Bash, execute `bash scripts/criar-secrets.sh`. O script cria uma chave PKCS12 com alias `uaiglass`, senha aleatória e um arquivo `secrets.txt` na pasta privada `~/.uaiglass-signing`. Faça backup seguro e offline da chave e da senha. Não coloque esses arquivos no repositório ou em chats. Se já possui outra chave de publicação, configure os valores correspondentes em vez de executar o gerador.

No GitHub, em Settings > Secrets and variables > Actions > New repository secret, cadastre:
- `ANDROID_KEYSTORE_BASE64`: conteúdo Base64 em uma linha do arquivo de chave.
- `ANDROID_KEYSTORE_PASSWORD`: senha do keystore.
- `ANDROID_KEY_ALIAS`: alias da chave (`uaiglass` se gerada pelo script).
- `ANDROID_KEY_PASSWORD`: senha da chave (mesma do keystore para PKCS12 gerado pelo script).

`GITHUB_TOKEN` é fornecido automaticamente pelo GitHub Actions. Não crie PAT para o workflow. A permissão `contents: write` está restrita aos jobs/workflow de publicação. Se sua organização bloquear essa permissão, ajuste a política com um administrador.

## Publicar
Envie o projeto para o repositório correto e execute Gerar APK na branch padrão (normalmente main). O workflow compila, executa Lint, assina e verifica o APK, gera update.json e publica a tag da versão atual com um único APK e os metadados. Gerar Release é uma alternativa manual que reutiliza Gerar APK. Fora da branch padrão não há distribuição. Apenas relatórios Lint são enviados como artefatos. Releases públicas existentes não são sobrescritas; não são removidos artefatos históricos. O repositório deve ser público para acesso pelo atualizador sem autenticação. Não inclua chaves ou tokens no APK.

## Atualizações no app
O repositório do build no GitHub Actions é incorporado automaticamente (não contém credenciais). Builds locais podem configurar proprietário/repositório em Atualizações. O atualizador lê `releases/latest/download/update.json`, compara versionCode e baixa o APK de release correspondente. Download automático é opt-in e consulta ao abrir/voltar ao app; não há verificação agendada com o app fechado. O Wi-Fi é padrão; a opção pode ser desligada antes de iniciar o download. Android DownloadManager continua downloads enfileirados em segundo plano, sujeito a regras do sistema. A tela exibe bytes, porcentagem, velocidade estimada por amostragem de 1 segundo, ETA, estados e opções de cancelar/repetir. Cancelar suprime o download automático da mesma versão; repetir reinicia manualmente. Ao instalar, verifica tamanho, SHA-256, pacote e versionCode; O atualizador também compara os certificados atuais do APK baixado com os da instalação; Android valida a assinatura e solicita confirmação. Em Android 8+ pode exigir autorização para instalar apps desta fonte. A assinatura persistente é a garantia de identidade da atualização; SHA-256 verifica integridade, não substitui a assinatura. A troca de repositório é manual e deve apontar para fonte confiável.

Testes de download, instalação e publicação real ainda pendentes. Não inclui servidor, token no APK, nem instalação silenciosa.

## Diagnóstico de HTTP 404
Abra a página Releases pelo botão da central. Execute Gerar Release com os quatro secrets existentes e confira a presença de `update.json` e `UaiGlass-1.0.25.apk` na release pública mais recente. A partir de 1.0.23, confira a etapa Publicar APK único e conferir atualização pública do workflow Gerar APK na branch padrão. O fluxo manual Gerar Release permanece como alternativa. O botão Copiar diagnóstico inclui versão, fonte e estado, sem credenciais.

## Diagnóstico da assinatura
Nos logs de ambos os workflows, procure `Signer #1 certificate SHA-256 digest` na etapa Assinar e verificar APK. Os certificados devem coincidir. Não confunda esse digest com o SHA-256 do arquivo APK, que muda a cada versão. Se a instalação anterior era debug (até 1.0.8), pode ser necessário desinstalar uma única vez e instalar a release assinada. Se já era release com a mesma chave e o versionCode é crescente, não desinstale: investigue a mensagem do Android e compare os certificados dos APKs. Não gere outros secrets nem substitua a chave.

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
