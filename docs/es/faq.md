# Preguntas frecuentes

[English](../faq.md) · [简体中文](../zh-CN/faq.md) · **Español** · [Português](../pt-BR/faq.md) · [Deutsch](../de/faq.md) · [Français](../fr/faq.md) · [Русский](../ru/faq.md) · [한국어](../ko/faq.md)

[Inicio](../../README.es.md) · [Preguntas frecuentes del servicio](https://hashcheck.xexle.com/faq?lang=es)

## ¿Necesito una clave o una cuenta de pago?

Las consultas públicas son gratuitas y no requieren clave de API. Para [añadir registros de forma automática](validators.md) necesitas autorización previa.

## ¿Puedo usar el nombre del archivo, MD5 o un hash perceptual?

Calcula el SHA-256 de los bytes del archivo. Cambiarle el nombre no modifica el hash. HashCheck busca coincidencias exactas y no puede determinar la similitud entre archivos.

## ¿Por qué está vacía la respuesta?

Por defecto, la consulta devuelve solo las coincidencias. Comprueba primero `status` y `message`. Para obtener un resultado explícito por cada hash, pide `include_missing=1` y compara las claves devueltas con los datos de entrada. Consulta los [errores de la API](api.md).

## ¿Basta una coincidencia para bloquear a un usuario?

Una coincidencia indica que existe un registro. Revisa su fuente, el contexto y las normas de tu plataforma. Los avisos de usuarios no están verificados. La ausencia de un registro tampoco garantiza que el archivo sea seguro.

## ¿Puedo hacer pruebas sin conectarme a HashCheck?

Sí. [Ejecuta las pruebas de contrato](../../CONTRIBUTING.es.md) con un servidor local y datos sintéticos. Los comandos habituales del cliente utilizan el servicio en línea.

## ¿Dónde puedo notificar un registro incorrecto?

Contacta con el [equipo de soporte de Xexle](https://xexle.com/contact). Evita publicar hashes, tokens o detalles del caso en incidencias públicas.
