# Início rápido

[English](../quick-start.md) · [简体中文](../zh-CN/quick-start.md) · [Español](../es/quick-start.md) · **Português** · [Deutsch](../de/quick-start.md) · [Français](../fr/quick-start.md) · [Русский](../ru/quick-start.md) · [한국어](../ko/quick-start.md)

[Início](../../README.pt-BR.md)

## Verificar um arquivo

Abra a pasta do projeto e escolha **apenas um comando**. Todos os exemplos verificam o mesmo arquivo README local e enviam uma solicitação real ao HashCheck. Para experimentar os clientes sem enviar hashes ao serviço, use os [testes locais](../../CONTRIBUTING.pt-BR.md).

| Linguagem | Comando a executar na raiz do repositório |
| --- | --- |
| Python | `python3 clients/python/xexle_hashcheck.py file README.md` |
| JavaScript | `node clients/javascript/cli.mjs file README.md` |
| TypeScript | `node clients/typescript/cli.mts file README.md` |
| PHP | `php clients/php/cli.php file README.md` |
| Bash | `bash clients/bash/hashcheck.sh file README.md` |
| Go | `(cd clients/go && go run ./cmd/hashcheck file ../../README.md)` |
| Rust | `cargo run --locked --manifest-path clients/rust/Cargo.toml -- file README.md` |
| C# | `dotnet run --project clients/csharp -- file README.md` |
| Java | `sh clients/java/build.sh && java -cp clients/java/build:clients/java/build/gson.jar com.xexle.hashcheck.HashCheck file README.md` |

Os comandos funcionam no macOS e no Linux. Na primeira compilação, Java e Rust podem baixar dependências. O TypeScript usa o módulo que está na pasta JavaScript ao lado. Consulte os [requisitos](../../README.pt-BR.md).

## Alterar a entrada

Substitua `file README.md` no fim do comando por uma das opções a seguir.

- `hash DIGEST [DIGEST ...]` verifica hashes SHA-256 de 64 caracteres hexadecimais. As chaves da saída são os hashes em letras minúsculas.
- `file "my file.bin"` verifica um arquivo comum. A chave da saída é o caminho local.
- `dir ./uploads` verifica os arquivos comuns do diretório e dos subdiretórios, ignorando links simbólicos. Se o diretório estiver vazio, retorna `{}` sem enviar solicitações.

Em caso de sucesso, o comando imprime um objeto JSON com os [códigos de resultado](response-codes.md). Em caso de falha, grava uma mensagem de diagnóstico em stderr e termina com um código de saída diferente de zero. Confira esse código antes de ler a saída. Respeite o [limite compartilhado por IP](limits.md) mesmo ao usar programas diferentes.

Para fazer uma solicitação HTTP direta, consulte o [exemplo com curl](api.md). Para usar uma biblioteca, veja os [exemplos de integração](../../examples/README.pt-BR.md).
