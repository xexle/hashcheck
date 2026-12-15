# Instruções para um assistente de programação com IA

[English](integration.md) · [简体中文](integration.zh-CN.md) · [Español](integration.es.md) · **Português** · [Deutsch](integration.de.md) · [Français](integration.fr.md) · [Русский](integration.ru.md) · [한국어](integration.ko.md)

[Início](../README.pt-BR.md)

Use estas instruções para integrar consultas somente de leitura do HashCheck a um aplicativo.

> Escolha o [cliente](../README.pt-BR.md) correspondente à linguagem do aplicativo. Mantenha os arquivos no dispositivo do usuário. Calcule o SHA-256 lendo os bytes originais em fluxo. Envie apenas os hashes cuja consulta o usuário autorizou. Nunca envie o arquivo, o nome dele ou o caminho.
>
> Se implementar seu próprio cliente HTTP, siga a [referência da API](../docs/pt-BR/api.md). Use HTTPS com solicitações POST e os campos de formulário `hashes` e `include_missing=1`. Converta os hashes para minúsculas e remova as duplicatas. Verifique até 100 hashes por solicitação e aguarde pelo menos 10 segundos entre solicitações do mesmo IP. Coordene as tarefas simultâneas. Mantenha a verificação TLS ativa e configure tempos limite.
>
> Considere o resultado inconclusivo se houver falha de rede, solicitação recusada, resposta incompleta, mensagem não vazia ou código inválido. Respeite o tempo de espera indicado e pare se o acesso for negado. Preserve os [quatro rótulos de origem](../docs/pt-BR/response-codes.md) e exija revisão humana antes de aplicar qualquer restrição. Não exclua arquivos nem bloqueie usuários com base apenas em uma correspondência.
>
> Teste com dados sintéticos e o [ambiente de testes local](../CONTRIBUTING.pt-BR.md). Não chame a API em produção sem a permissão do operador. Não envie registros, não renove credenciais nem grave segredos em logs. Informe exatamente quais testes foram executados.
