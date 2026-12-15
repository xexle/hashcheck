# API de consulta

[English](../api.md) · [简体中文](../zh-CN/api.md) · [Español](../es/api.md) · **Português** · [Deutsch](../de/api.md) · [Français](../fr/api.md) · [Русский](../ru/api.md) · [한국어](../ko/api.md)

[Início](../../README.pt-BR.md) · [OpenAPI](../../openapi/openapi.yaml) · [Documentação do serviço](https://hashcheck.xexle.com/api?lang=pt)

A consulta pública em `https://hashcheck.xexle.com/api/check` é gratuita e dispensa autenticação. Use parâmetros na URL com GET ou campos de formulário com POST. Prefira POST para evitar que os hashes apareçam na URL. Envie os dados em um formulário. O serviço não aceita requisições com corpo em JSON.

## Requisição

O comando abaixo envia uma requisição real para consultar o hash SHA-256 dos três bytes `abc`.

```sh
curl --fail --silent --show-error --max-time 30 \
  --data-urlencode 'hashes=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad' \
  --data 'include_missing=1' \
  https://hashcheck.xexle.com/api/check
```

| Campo | Obrigatório | Valor |
| --- | --- | --- |
| `hashes` | Sim | De 1 a 100 hashes SHA-256 de 64 caracteres hexadecimais cada, separados por vírgulas. |
| `include_missing` | Não | O valor `1` solicita um código explícito para cada hash aceito. Por padrão, a resposta inclui apenas as correspondências. |
| `found_only` | Não | Opção legada. O valor `0` também solicita os resultados completos. Prefira `include_missing=1`. |

O serviço também aceita espaços em branco e ponto e vírgula como separadores. Ele converte os valores para minúsculas, ignora entradas inválidas, remove duplicatas e para ao atingir o limite. Valide todos os dados antes de enviá-los e divida listas grandes em lotes. Não misture campos de formulário com parâmetros na URL. Basta usar `include_missing=1` ou `found_only=0` para obter os resultados completos.

## Resposta

Este exemplo mostra uma resposta completa para um hash sem correspondência. Os registros podem mudar.

```json
{
  "status": true,
  "data": {
    "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad": 0
  }
}
```

O objeto `data` associa cada hash retornado a um [código de origem](response-codes.md). No modo padrão, uma consulta concluída sem correspondências retorna `{"status":true,"data":{}}`.

## Erros e limites

```json
{"status":true,"data":{},"message":"Please wait 7 seconds before the next request."}
```

1. Interrompa o processamento se a rede falhar, o status HTTP indicar falha ou o JSON for inválido.
2. Verifique se `status` tem o valor booleano `true`. Se `message` contiver texto, considere a consulta incompleta mesmo que o status seja verdadeiro. O serviço pode responder assim em caso de entrada inválida, limite de requisições atingido ou bloqueio de acesso.
3. No modo completo, verifique se cada hash solicitado tem um valor inteiro entre 0 e 3. Se faltar algum resultado, a consulta está incompleta.
4. Respeite o [intervalo entre requisições](limits.md). Se o acesso for negado, interrompa os envios. Um erro não indica ausência de correspondência.

Os exemplos realizam apenas operações de leitura. A [API de validadores](validators.md) explica como enviar registros e renovar credenciais.
