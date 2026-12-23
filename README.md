# Artemis — Rebuild 005

**Versão:** `0.5.0-rebuild005` · **Version code:** `5`  
**ABI:** ARM64 (`arm64-v8a`) · **Min SDK:** 28 (Android 9)  
**Compile/Target SDK:** 37 · **JDK:** 21 · **Gradle CI:** 9.8.1

## Objetivo
Esta entrega prepara o repositório para que o GitHub Actions consiga identificar e preparar o projeto Android, mesmo quando o código-fonte é fornecido como um ZIP. Não declara novas integrações funcionais de media/IPTV.

## GitHub Actions
O workflow está em `.github/workflows/android.yml`. Se o projeto já estiver na raiz, constrói diretamente. Se encontrar um único `*SOURCE*.zip`, extrai-o, localiza `settings.gradle.kts` e prepara a pasta de trabalho.

**Importante:** GitHub só deteta workflows já commitados em `.github/workflows/` no branch. Um YAML dentro de um ZIP não consegue iniciar a própria execução. Na primeira instalação, extrair e enviar o conteúdo deste pacote para a raiz do repositório, ou enviar primeiro o workflow e os scripts.

## Resultado
Após sucesso, o APK debug ARM64 é publicado como artefacto `artemis-rebuild-005-debug-arm64`. Os relatórios/logs disponíveis são publicados mesmo quando a compilação falha.

## Execução local
Com JDK 21, Gradle 9.8.1 e Android SDK API 37/Build Tools 36.0.0:
```bash
bash scripts/bootstrap.sh
bash scripts/build.sh
```
O Gradle Wrapper não está incluído; a CI instala Gradle através da action.

## Validação
O código e workflow foram revistos estaticamente e os ZIPs foram verificados. Não foi executado Gradle, não foi gerado APK nem foi executada a GitHub Actions. A compatibilidade AGP 9.4.0 / Gradle 9.8.1 / Kotlin Compose plugin 2.5.0 permanece por validar.
