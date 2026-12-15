# Quais dados saem do seu dispositivo

[English](../privacy.md) · [简体中文](../zh-CN/privacy.md) · [Español](../es/privacy.md) · **Português** · [Deutsch](../de/privacy.md) · [Français](../fr/privacy.md) · [Русский](../ru/privacy.md) · [한국어](../ko/privacy.md)

[Início](../../README.pt-BR.md) · [Termos de uso](https://hashcheck.xexle.com/terms?lang=pt)

Os clientes leem os arquivos localmente para calcular o SHA-256. A consulta envia os hashes e a opção `include_missing` por HTTPS. O conteúdo, os nomes e os caminhos dos arquivos ficam no dispositivo. O serviço consegue ver os dados usuais da conexão, como o seu endereço IP.

Um hash permite relacionar arquivos idênticos. Quando necessário, trate os hashes e os relatórios locais como dados sensíveis. Verifique apenas o material que você tem autorização para processar. Restrinja o acesso aos resultados, evite gravar solicitações completas em logs e não anexe arquivos reais nem hashes privados a discussões públicas.

O HashCheck armazena os registros enviados e um conjunto limitado de metadados. Para manter o serviço e evitar abusos, pode processar horários de solicitações, endereços IP, limites de acesso e atividades dos validadores. As contagens diárias agregadas podem ser mantidas por tempo indeterminado sem os hashes enviados, os endereços IP ou as credenciais dos validadores. Leia os termos do serviço antes da integração.
