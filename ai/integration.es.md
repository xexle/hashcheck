# Instrucciones para un asistente de programación con IA

[English](integration.md) · [简体中文](integration.zh-CN.md) · **Español** · [Português](integration.pt-BR.md) · [Deutsch](integration.de.md) · [Français](integration.fr.md) · [Русский](integration.ru.md) · [한국어](integration.ko.md)

[Inicio](../README.es.md)

Usa estas instrucciones para integrar consultas de solo lectura de HashCheck en una aplicación.

> Elige el [cliente](../README.es.md) para el lenguaje de la aplicación. Mantén los archivos en el dispositivo del usuario. Calcula el SHA-256 leyendo los bytes originales como un flujo de datos. Envía únicamente los hashes cuya consulta haya autorizado el usuario. Nunca subas un archivo, su nombre ni su ruta.
>
> Si implementas tu propio cliente HTTP, sigue la [referencia de la API](../docs/es/api.md). Usa HTTPS y solicitudes POST con los campos de formulario `hashes` e `include_missing=1`. Convierte los hashes a minúsculas y elimina los duplicados. Comprueba hasta 100 hashes por solicitud y espera al menos 10 segundos entre solicitudes desde una misma IP. Coordina las tareas simultáneas. Mantén activa la verificación TLS y configura tiempos de espera.
>
> Considera el resultado indeterminado si hay fallos de red, solicitudes denegadas, respuestas incompletas, mensajes no vacíos o códigos no válidos. Respeta los tiempos de espera indicados y detente si se deniega el acceso. Conserva las [cuatro etiquetas de origen](../docs/es/response-codes.md) y exige una revisión humana antes de aplicar restricciones. No elimines archivos ni bloquees usuarios basándote únicamente en una coincidencia.
>
> Prueba la integración con datos sintéticos y el [entorno de pruebas local](../CONTRIBUTING.es.md). No llames a la API en producción sin permiso del operador. No envíes registros, no renueves credenciales ni guardes secretos en los registros de actividad. Informa con precisión de las pruebas realizadas.
