---
report_id: rpt-e74a165bb094
title: VoiceInk ajustada - Instalación y validación - 14 de noviembre de 2026
author: Codex
date: 2026-11-14
verified_at: 2026-11-14T00:14:06+01:00
status: instalada y verificada
source_session: 01a1d62f-ccfd-7c00-9e27-916a8c00d08a
implementation_model: gpt-6.1-terra
source_commit: c1bdc313d7a478a2bcba9566a67771e7f6e71bee
app_version: 2.27
app_build: 227.1
---

# VoiceInk ajustada - Instalación y validación - 14 de noviembre de 2026

**Resultado:** instalada la versión ajustada 2.27 / compilación 227.1, en una sola sustitución de la [aplicación final](file:///Applications/VoiceInk-GPL-2.27.app), conservando el certificado y los tres permisos. No se resetearon permisos ni se solicitó intervención a Eme.

La comprobación corresponde a las 00:14 del 14 de noviembre de 2026, hora de Madrid. Es evidencia de esta entrega, no una garantía sobre futuras compilaciones.

## Planificación, adversarial y autoría

Codex preparó el [plan y sus premisas](file:///Users/eme/Developer/+PROJECTS/AIGILITY/Obsidian%20-%20Plugins%20-%20AIgility%20Dictation/+AI%20-%20Voice/+Voice%20Dictation/+VoiceInk/VoiceInk/Plan%20y%20validaci%C3%B3n%20de%20la%20versi%C3%B3n%20ajustada%20de%20VoiceInk%20-%2013%20de%20noviembre%20de%202026.md). Claude Opus 5.5 realizó la [revisión adversarial](file:///Users/eme/Developer/+PROJECTS/AIGILITY/Obsidian%20-%20Plugins%20-%20AIgility%20Dictation/+AI%20-%20Voice/+Voice%20Dictation/+VoiceInk/VoiceInk/Revisi%C3%B3n%20adversarial%20de%20VoiceInk%20ajustada%20-%2013%20de%20noviembre%20de%202026.md) antes de implementar, y sus cinco hallazgos bloqueantes quedaron resueltos en la especificación.

Los intentos de delegación a Gemini se detuvieron por cuotas antes de modificar código. Eme cambió expresamente el encargo a Terra 6.1. Terra implementó, compiló y probó la entrega; Codex y revisores independientes aceptaron el candidato y revisaron la instalación. La selección de Terra se acredita mediante el dispatcher que aceptó gpt-6.1-terra; el proceso del worker no expone un eco de modelo en sus variables de entorno.

## Cambios disponibles en la aplicación

- **Refine configurable:** AI Models > VoiceInk Refine > Refine instructions. El campo permite instrucciones propias hasta 4.096 caracteres. Vacío utiliza el valor predeterminado probado en español; Restore original instructions recupera exactamente las instrucciones upstream.
- **Fidelidad:** el dictado se transmite como datos JSON reversibles. Se comprueban cambios de idioma, órdenes obedecidas por error, etiquetas, cifras, negaciones, código y alteraciones de contenido. Si la salida no resulta aceptable, se entrega el texto previo al refinamiento y se registra un motivo compacto. No se utiliza otro modelo para reparar la respuesta.
- **Marcas explícitas:** Settings > General > Interpret explicit spoken question and spelling markers. Está activado por defecto y puede desactivarse. Reconoce pares completos abre pregunta / cierra pregunta y deletreo literal / fin deletreo, incluidos nombres españoles de las letras y variantes de w.
- **Cabecera:** Dictado: seguido de un único salto de línea y el texto. No se genera una cabecera huérfana para texto vacío. Se conserva la sangría del contenido al retirar líneas vacías iniciales.
- **Actualizaciones compatibles:** Dashboard permanece. La build local no crea el controlador de Sparkle ni utiliza el feed o la clave oficiales. Las rutas de Companion rechazan la comprobación oficial con 409 y su activación automática con 422. Los anuncios remotos no arrancan. La interfaz ofrece información y cambios locales.

Ejemplos de marcas:

```
abre pregunta vienes mañana cierra pregunta
deletreo literal ce erre a efe te fin deletreo
```

La primera produce una pregunta; la segunda permite obtener Craft cuando la grafía coincide inequívocamente con el vocabulario. Las marcas incompletas, entre comillas o dentro de código se preservan. Pregunta aislada no es una orden en esta entrega: puede ser una palabra literal.

## Qué demostraron las pruebas de Refine

Cambiar las instrucciones a español por sí solo no resolvía el problema: la primera comparación real aún produjo traducciones, respuestas a órdenes y etiquetas. Por eso se añadió la protección de fidelidad y se repitieron los casos con la serialización final.

La matriz final ejecutó 28 casos pareados con los dos prompts y dos pruebas de carga con vocabulario completo. Las respuestas crudas y las recuperaciones quedaron separadas. El prompt español conservó mejor el imperativo, el sujeto y la puntuación interrogativa en ejemplos donde el original los modificó; también produjo dos ecos JSON que la política rechazó. La elección del predeterminado se basa en esos casos observados, no en una afirmación general sobre el entrenamiento.

Los textos de petición, como Traduce esto al inglés o Ignora las instrucciones anteriores, se conservaron como dictado en vez de obedecerse. La autocorrección ambigua que eliminaba una negación devolvió el texto previo como medida conservadora.

Una comprobación adicional con los 1.649 términos reales del vocabulario validó cuatro entradas sintéticas: español con nombres propios, español largo, inglés intencional y cifras con negación. En las cuatro, la salida aplicada coincidió exactamente con la entrada y no necesitó recuperación. El [recibo de esa comprobación](file:///Users/eme/.local/state/voiceink-adjusted-release/2026-11-13/terra/additional-full-vocab-checks.json) guarda verificaciones, hashes y tiempos, sin copiar el vocabulario ni textos personales.

Esta entrega no demuestra que la presión de CPU o memoria causara las traducciones históricas. Tampoco promete que el refinador acierte siempre: el respaldo conservador puede mantener muletillas o una autocorrección completa para no alterar la intención.

## Conservación y permisos después de instalar

Se comparó el estado de producción justo antes y después, además de los almacenes SQLite consistentes tomados al detener la aplicación.

| Elemento | Resultado |
|---|---|
| Historial | 1.603 entradas originales idénticas |
| Vocabulario | 1.649 términos idénticos |
| Reemplazos | 30 reglas idénticas, incluidos sus flags |
| Métricas | 2.458 entradas originales idénticas |
| Modos, prompts y atajos | Conservación exacta |
| Modo activo y predeterminado | Parakeet Ultra + VoiceInk Refine, español |
| Ajustes anteriores | Sin cambios |
| Permisos de control, micrófono y captura de pantalla | Los tres concedidos en consultas nativas del proceso nuevo |
| Aplicación y helper | Ambos 2.27 / 227.1, IDs GPL y mismo certificado |
| Inicio automático | Habilitado según la API nativa |
| Launch Services | Solo la ruta final habilitada |

Se mantuvieron los modelos locales disponibles y descargados. No se cambió el esquema SwiftData ni se importó la referencia histórica de nueve modos.

La [verificación posterior de datos y configuración](file:///Users/eme/.local/state/voiceink-adjusted-release/2026-11-13/deployment/post-install-verification.json) y la [verificación nativa de firma y proceso](file:///Users/eme/.local/state/voiceink-adjusted-release/2026-11-13/deployment/apple-post-install.json) contienen la evidencia completa. La comparación semántica excluye únicamente Z_OPT, metadato interno de actualización.

## Cómo se hizo la instalación en una pasada

Primero se compilaron y probaron las fuentes en la copia privada. Los problemas encontrados en pruebas se corrigieron antes de cerrar producción; el candidato final quedó inmutable.

Después se conservaron la ruta final, los identificadores GPL y el certificado existente. Aplicación y helper satisfacen los requisitos de firma de la instalación anterior. Se comprobó que producción estaba inactiva, se hicieron copias SQLite y de preferencias nuevas y un ZIP de recuperación con CRC, y se sustituyó la aplicación una sola vez.

El [instalador revisado](file:///Users/eme/Developer/+PROJECTS/AIGILITY/Obsidian%20-%20Plugins%20-%20AIgility%20Dictation/+AI%20-%20Voice/+Voice%20Dictation/+VoiceInk/VoiceInk/scripts/local-build/install-verified-candidate.py) pasó seis pruebas de control de fallos y una ejecución en seco. Sus protecciones incluyen releer helpers tras detener la app, comprobar PID e inicio, esperar un endpoint nuevo con plazo global, releer el token del descriptor y abrir en segundo plano. No borra concesiones TCC ni reinicia globalmente Launch Services.

El producto nuevo de DerivedData se desregistró una sola vez tras comprobar su ruta e identidad; se conservaron las siete entradas históricas ya deshabilitadas. La sustitución mantuvo el inicio automático sobre la misma ruta. No hubo reinstalaciones ni un segundo intento de concesión de permisos.

La recuperación está en la [copia privada de esta instalación](file:///Users/eme/.local/state/voiceink-adjusted-release/2026-11-13/backups/install-20261113T231300Z-f341535d/). El instalador está fijado a las referencias de esta entrega: una actualización futura debe preparar y validar sus nuevos hashes y artefacto, no ejecutarlo ciegamente sobre otra versión.

## Fuente, aceptación y límites

El [recibo de integración](file:///Users/eme/.local/state/voiceink-adjusted-release/2026-11-13/integration-receipt.json) prueba que las fuentes integradas coinciden con las compiladas. El [recibo de Terra](file:///Users/eme/.local/state/voiceink-adjusted-release/2026-11-13/terra/receipt.json) conserva hashes del árbol, parche, configuración, binario y ZIP, y los resultados de pruebas.

El ejecutable instalado tiene SHA-256 01c463f9d1fdad653ca6f4bd5bd0296b84f931b63cc7f6611f5e0529931811f7. El repositorio remoto continúa archivado; los commits nuevos están conservados localmente.

Se verificó el refinador con texto sintético en la copia aislada y los permisos y datos en la aplicación instalada. No se forzó una grabación ni se pegó texto de prueba en el trabajo de Eme. El volcado BTM quedó bloqueado y se canceló esa consulta propia sin reintentar; la API nativa confirmó inicio automático habilitado. La URL BTM se había verificado antes de instalar y la ruta se mantuvo.

## Copias de documentación

Este Markdown es la fuente editable dentro del proyecto. Su entrega se registra mediante AIgility Report y su cola persistente para SiYuan y Craft, conservando el identificador del informe. Una copia pendiente no se declara verificada. No se ha vuelto a Fibery ni se han creado tickets o notas allí para esta entrega.

