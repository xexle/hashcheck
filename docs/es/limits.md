# Límites de solicitudes

[English](../limits.md) · [简体中文](../zh-CN/limits.md) · **Español** · [Português](../pt-BR/limits.md) · [Deutsch](../de/limits.md) · [Français](../fr/limits.md) · [Русский](../ru/limits.md) · [한국어](../ko/limits.md)

[Inicio](../../README.es.md) · [Límites actuales del servicio](https://hashcheck.xexle.com/api?lang=es)

| Operación | Hashes válidos por solicitud | Intervalo mínimo |
| --- | ---: | --- |
| Consultas en la web y por API, en conjunto | 100 | 10 segundos por IP |
| [Aviso de usuario en línea](https://hashcheck.xexle.com/add?lang=es) | 3 | 15 minutos por IP |
| [Envío de un validador autorizado](validators.md) | 10 000 | 5 segundos |

Para consultar 215 hashes distintos, envía 100, espera al menos 10 segundos, envía otros 100, espera lo mismo y envía los 15 restantes. Los clientes lo hacen automáticamente en una sola llamada. Mantienen las rutas de los archivos y los resultados en memoria. Divide los directorios muy grandes en tareas más pequeñas.

Las distintas llamadas, los procesos y las personas que usan la misma IP pública comparten el límite de consultas. Si hace falta, usa una cola compartida. Si el servicio pide que esperes, respeta el intervalo indicado. No sigas reintentando solicitudes bloqueadas. Para integraciones de mayor volumen, contacta con el [equipo de soporte](https://xexle.com/contact).
