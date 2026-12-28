# updattt - updates do trick

Repositório do updater do app **WhatsApp Normal by trick** (`com.whatsapp.trick`).
O app lê o `update.json` (branch `main`) e compara o `VERSION_CODE` com a versão atual (35000 = 3.50.0).

## Como funciona no app
- `trick.updater.UpdateHandler` busca `https://raw.githubusercontent.com/trick0xc/updattt/main/update.json`
  no boot da HomeActivity (no máximo 1x a cada 4h, pref `trick_updater_last_check`).
- Se `VERSION_CODE` > versão atual (`WaInfo.getVersion()` = 35000), mostra o diálogo
  "New update! V<VERSION_NAME>" com o `CHANGELOG` e o botão de download.
- O download baixa o `SECONDARY_PACKAGE` para `Android/data/com.whatsapp.trick/files/base.apk` e abre o
  instalador do Android via FileProvider (`com.whatsapp.trick.fileprovider`).

## Campos do update.json
| campo | uso |
|---|---|
| `VERSION_NAME` | nome mostrado no diálogo (ex.: `3.50.1` → "New update! V3.50.1") |
| `VERSION_CODE` | inteiro; precisa ser MAIOR que o do app instalado (atual 35000) |
| `WEBSITE_URL` | link aberto quando o app não pode baixar direto (ou página do projeto) |
| `PRIMARY_PACKAGE` / `SECONDARY_PACKAGE` | URL do APK (o app usa o SECONDARY_PACKAGE) |
| `CHANGELOG` | lista de strings (cada uma vira "— linha" no diálogo) |

## Como publicar uma versão nova
1. Suba o APK assinado (`trick-signedN.apk`, renomeie para `trick.apk`) em **Releases → Draft a new release**
   (tag ex. `v3.50.1`) com o asset chamado exatamente **`trick.apk`**. O link
   `https://github.com/trick0xc/updattt/releases/latest/download/trick.apk` sempre aponta para o último release.
2. Edite o `update.json`: `VERSION_NAME`, `VERSION_CODE` (maior que o anterior) e `CHANGELOG`.
3. Commit + push para `main` (ou rode `python publish.py 3.50.1 35001 "nota 1" "nota 2"`).

Pronto: quem estiver com versão antiga recebe o diálogo de update no próximo boot.
