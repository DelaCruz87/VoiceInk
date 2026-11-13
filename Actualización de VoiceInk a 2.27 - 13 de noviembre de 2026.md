---
report_id: rpt-5f3bfaa0d398
title: Actualización de VoiceInk a 2.27 - 13 de noviembre de 2026
author: Codex
date: 2026-11-13
status: verificado
source_session: 01a1d62f-ccfd-7c00-9e27-916a8c00d08a
craft_root_block_id: bebbc53e-92a9-edc1-2186-daea78857dd8
craft_url: https://docs.craft.do/editor/d/ae0e2b12-b647-076b-76d4-4c88f0b04030/331a359c-5c95-7b7c-a3b5-d9916ccb8294
---

# Actualización de VoiceInk a 2.27 - 13 de noviembre de 2026

**Resultado verificado:** VoiceInk 2.27/227 está instalada una sola vez, conserva los ajustes y datos anteriores y ha completado dos dictados reales de Eme. El refinamiento local con Gemma también está verificado.

ID del informe: rpt-5f3bfaa0d398. Autor: Codex. Fecha de comprobación: 13 de noviembre de 2026. Este informe describe el estado observado en esa fecha; los recuentos posteriores pueden crecer con el uso.

[Markdown fuente](file:///Users/eme/Developer/+PROJECTS/AIGILITY/Obsidian%20-%20Plugins%20-%20AIgility%20Dictation/+AI%20-%20Voice/+Voice%20Dictation/+VoiceInk/VoiceInk/Actualizaci%C3%B3n%20de%20VoiceInk%20a%202.27%20-%2013%20de%20noviembre%20de%202026.md) · [Ticket 2044 de Fibery](https://enso-space.fibery.io/Objetos/Agenda_-_Tareas/2044) · [Incidencia 100 de ENSO](https://github.com/DelaCruz87/ENSO/issues/100)

## Alcance y resultado

El encargo era actualizar con upstream sin perder los ajustes locales, revisar el propósito y vigencia de cada fix antes de retirarlo y preparar una sola instalación final que evitase repetir la concesión de permisos.

La [aplicación instalada](file:///Applications/VoiceInk-GPL-2.27.app) conserva el identificador com.prakashjoshipax.VoiceInk.GPL y su helper com.prakashjoshipax.VoiceInk.GPL.RefineXPC. Se comprobaron su versión, la ruta real del ejecutable, las firmas y la conservación de los datos.

La base estable elegida es [VoiceInk v2.27](https://github.com/Beingpax/VoiceInk/releases/tag/v2.27), publicada el 11 de noviembre de 2026, revisión upstream b5d1be9a7c7377dd059f37bb3e0f791b802d4001. La revisión local del código compilado está documentada en el [recibo del commit 39fbc717](file:///Users/eme/.local/state/voiceink-update/2026-11-13-01a1d62f/commit-local-39fbc717.txt) y la [procedencia de la fuente](file:///Users/eme/.local/state/voiceink-update/2026-11-13-01a1d62f/procedencia-fuente.json).

## Revisión de los ajustes locales

Se conservaron o adaptaron los 28 archivos con funcionalidad local:

- Identidad GPL, nombre visible versionado, helper XPC con identificador propio y espacio de nombres de Keychain. Su finalidad es mantener identidad, rutas de datos y credenciales.
- Prefijo literal de salida Transcript, adaptado a las nuevas rutas de entrega de texto.
- Los cinco archivos de Companion, su ciclo de vida, el servidor local autenticado, el descriptor de conexión y sus pruebas.
- Aislamiento de almacenes, grabaciones, importaciones, limpieza y estadísticas entre la instalación real y las pruebas.
- Aislamiento de las builds CompanionTest para que no registren atajos globales ni AppShortcuts.
- Semántica de reemplazos desactivados y utilidad del diccionario.
- Empaquetado versionado y comprobación de la versión y la firma del artefacto.

Se adaptaron los metadatos 2.27/227 del helper, la ruta de whisper bajo Developer, las API nuevas del actualizador y los campos añadidos a la copia general. Los dos conflictos de integración, en el pegado y los atajos de grabación, se resolvieron conservando la finalidad local y comprobando después formato, puntuación y tecleo.

La única retirada de un ajuste anterior es CODE_SIGN_IDENTITY=- del [archivo de configuración local](file:///Users/eme/Developer/+PROJECTS/AIGILITY/Obsidian%20-%20Plugins%20-%20AIgility%20Dictation/+AI%20-%20Voice/+Voice%20Dictation/+VoiceInk/VoiceInk/LocalBuild.xcconfig). Esa asignación interfería con la selección de una firma estable; conservarla reproduciría la firma ad hoc y sus problemas de continuidad de permisos.

También se acotó la limpieza del [Makefile](file:///Users/eme/Developer/+PROJECTS/AIGILITY/Obsidian%20-%20Plugins%20-%20AIgility%20Dictation/+AI%20-%20Voice/+Voice%20Dictation/+VoiceInk/VoiceInk/Makefile) para que no borre la carpeta compartida de dependencias. Ahora limpia únicamente los productos de compilación del proyecto.

## Compilación, firma y permisos

La compilación final terminó correctamente. Aplicación y helper tienen versión 2.27/227, identificadores GPL y el mismo equipo firmante. La verificación profunda y estricta de firma pasó.

La instalación anterior estaba firmada ad hoc y su identidad dependía del hash exacto del ejecutable. La compilación final utiliza la identidad Apple Development existente; su requisito de identidad depende del certificado y del identificador, sin quedar ligado a una sola compilación. Esto establece continuidad para futuras actualizaciones con esa firma. Apple describe este comportamiento en [TN3127 sobre requisitos de firma](https://developer.apple.com/documentation/technotes/tn3127-inside-code-signing-requirements).

El cambio desde la firma anterior todavía necesitó la concesión protegida normal de macOS. Se utilizó la aplicación final en Ajustes y el mismo binario se reinició después de la autorización, sin recompilar. El control y la captura de pantalla son efectivos y sus registros corresponden al certificado nuevo. El inicio automático apunta a la instalación 2.27.

En el checkpoint anterior a la concesión posterior del micrófono, AVCaptureDevice mostraba notDetermined, aunque la ruta real AUHAL ya había capturado audio correctamente. Esa discrepancia diagnóstica también existía en la instalación anterior y no requirió recompilar ni resetear el micrófono. Después Eme concedió el permiso y el indicador pasó a granted, como confirma el [estado posterior de permisos, 13 de noviembre a las 20:53 UTC](file:///Users/eme/.local/state/voiceink-tuning/2026-11-13-01a1d62f/estado-actual-metadatos.json). La [verificación de permisos](file:///Users/eme/.local/state/voiceink-update/2026-11-13-01a1d62f/verificacion-permisos-final.json) conserva el checkpoint anterior; no describe el estado posterior.

## Conservación de datos y ajustes

El snapshot de la comparación semántica, tomado al finalizar la instalación y antes de los cambios posteriores de Eme, conservó exactamente los datos originales:

- 1.550 transcripciones.
- 1.648 términos de diccionario y 25 reemplazos.
- 2.408 métricas.
- 9 modos y 9 prompts.

Los prompts son idénticos. Los nueve modos solo añaden el campo autoSendKey; no se elimina ni cambia ningún campo original. Quince preferencias esenciales, incluidos atajos, modelo y Ollama, permanecen iguales. Se conservaron las dos preferencias de modelo Ollama que ya tenían valores diferentes.

La evidencia está en el [recibo de conservación](file:///Users/eme/.local/state/voiceink-update/2026-11-13-01a1d62f/conservacion-datos.json) y las [diferencias de modos](file:///Users/eme/.local/state/voiceink-update/2026-11-13-01a1d62f/diferencias-modos.json). Los 10 modos del registro histórico de octubre no se usaron como referencia frente a los 9 observados al comenzar esta actualización.

## Verificaciones funcionales

Las dos suites de integración de Companion terminaron con código 0. Cubren autenticación, estado, diccionario, historial, audio, ajustes, cola de selección de modelos, copias, revisión y proveedor simulado. También pasaron las comprobaciones de HTTP, formato, puntuación inteligente, tecleo, sintaxis de 398 archivos Swift, plist y diff.

La prueba con el Parakeet real y voz sintética completó inferencia, trabajo e inserción en historial. La comparación de 2.21 y 2.27 con exactamente el mismo audio y modelo produjo el mismo texto: las limitaciones léxicas de esa muestra ya existían. No se incluyen transcripciones en este informe. Véase la [comparación de Parakeet](file:///Users/eme/.local/state/voiceink-update/2026-11-13-01a1d62f/parakeet-v3-comparison.json).

La aceptación real se comprobó durante el uso normal de Eme, sin iniciar grabaciones adicionales: dos capturas posteriores al arranque de 2.27, de 5,44 y 273,37 segundos, elevaron el historial de 1.550 a 1.552 entradas. La última transcripción tardó 0,786 segundos y su refinamiento 12,319 segundos. Las 1.550 entradas anteriores permanecieron iguales. El [recibo de aceptación](file:///Users/eme/.local/state/voiceink-update/2026-11-13-01a1d62f/production-recording-acceptance-metadata.json) contiene solo metadatos.

La aceptación se limita a los recorridos observados; no se extrapola a todas las aplicaciones de destino.

## Refinamiento local con Gemma

Se restauró la etiqueta seleccionada gemma4:e2b-mlx con sus capas del registro oficial actual. El digest comprobado es f4a8449d17818601a45b32b22b90520b5c1c0327a27374bfb84e1974bb74104c. Se conservaron los ocho modelos de nube anteriores y no se cambiaron proveedores ni modos.

La prueba local de corrección con texto sintético pasó en 7,72 segundos, con cuatro tokens de salida. Se usó keep_alive=0 y no quedó ningún runner cargado después. Véanse la [recuperación del modelo](file:///Users/eme/.local/state/voiceink-update/2026-11-13-01a1d62f/ollama-selected-model-recovery.json) y la [prueba de refinamiento local](file:///Users/eme/.local/state/voiceink-update/2026-11-13-01a1d62f/ollama-local-refinement-proof.json).

Se verificó contra el registro oficial actual. No se dispone de un digest histórico que permita afirmar identidad byte a byte con los pesos de julio.

## Copias de recuperación y publicación del código

Se conservan el [archivo de recuperación 2.21](file:///Users/eme/.local/state/voiceink-update/2026-11-13-01a1d62f/VoiceInk-GPL-2.21-restauracion.zip) y el [archivo de la compilación final 2.27](file:///Users/eme/.local/state/voiceink-update/2026-11-13-01a1d62f/VoiceInk-GPL-2.27-compilacion.zip), comprobados. Las copias sueltas antiguas y de exportación se trasladaron de forma recuperable a la Papelera tras verificar las copias. La instalación activa es la aplicación de 2.27. Véase el [recibo de copias](file:///Users/eme/.local/state/voiceink-update/2026-11-13-01a1d62f/copias-aplicacion.json).

Los commits nuevos del fork nativo permanecen locales: GitHub devuelve 403 porque el repositorio está archivado y es de solo lectura. No se desarchivó. El remoto conserva la revisión anterior [a677446](https://github.com/DelaCruz87/VoiceInk/commit/a677446622867aff11685e79c772d901ae069cd9). No se presentan enlaces remotos a commits locales inexistentes en GitHub.

## Ubicación del informe y tercera copia

La instrucción vigente de Eme establece este Markdown dentro del proyecto real como fuente editable y una copia publicada mediante el conector de Craft bajo el proyecto existente. El identificador compartido permite incorporar después el recibo al manifiesto único de enso-report sin crear duplicados.

SiYuan queda como tercera copia pendiente. No se ha creado allí el informe. Su aplicación entra en Boot timeout a los 300 segundos y cierra limpiamente el kernel durante la preparación de la base de datos. Se comprobó un único arranque normal de recuperación; no se realizaron cambios de configuración, sincronización, índices o seguridad ni se continuó con un bucle de reinicios.

Una llamada nativa confirmó la inserción del [bloque propio +PROJECTS](siyuan://blocks/20261113211418-1ozgi56) y su [párrafo](siyuan://blocks/20261113211418-6lfomot) bajo el [documento Developer](siyuan://blocks/20261110232147-n278cp2). La lectura posterior falló porque el kernel se cerró. Esos dos identificadores deben reconciliarse antes de propagar la tercera copia. Ninguna de las creaciones anteriores de documentos llegó a confirmarse; tras el arranque se comprobó que no habían dejado documentos ni encabezados propios.

## Lecciones de permisos para la próxima reinstalación

La fila antigua de ScreenCapture seguía autorizada (auth_value 2) pero ligada al cdhash 13ac6... de la firma ad hoc anterior. Apagar y encender el interruptor mantuvo ese csreq antiguo. La solución aplicada fue `tccutil reset ScreenCapture com.prakashjoshipax.VoiceInk.GPL` y volver a añadir la [aplicación final instalada](file:///Applications/VoiceInk-GPL-2.27.app). No hizo falta resetear Accessibility después de que Eme añadiera la aplicación final.

Para la siguiente actualización se compara primero la identidad firmada y su designated requirement (la condición con la que macOS reconoce el código autorizado). Si la autorización ya corresponde al certificado y al identificador estables, se conserva. Si conserva el requisito de una firma antigua, se prepara el reset dirigido y la readición de la aplicación final antes de la primera autorización, evitando conceder permisos a una copia de compilación o a una versión retirada.

Antes de abrir la versión final se respaldan y se retiran las copias antiguas por su ruta exacta, y se cancelan sus registros concretos en Launch Services. La selección se limita a las copias verificadas; no se borran datos, llaveros ni otras aplicaciones. La [evidencia de copias](file:///Users/eme/.local/state/voiceink-update/2026-11-13-01a1d62f/copias-aplicacion.json) y los [registros de aplicaciones](file:///Users/eme/.local/state/voiceink-update/2026-11-13-01a1d62f/registros-aplicacion.json) documentan lo realizado en esta actualización.

La autenticación que exija macOS, incluido Touch ID, puede requerir intervención de Eme. El procedimiento reduce a una sola concesión la instalación final; no promete automatizar la autenticación del sistema. Tampoco justifica recompilar por un indicador diagnóstico del micrófono cuando la captura AUHAL real ya funciona.

La [guía de reinstalación en una sola pasada](file:///Users/eme/Developer/+PROJECTS/AIGILITY/Obsidian%20-%20Plugins%20-%20AIgility%20Dictation/+AI%20-%20Voice/+Voice%20Dictation/+VoiceInk/VoiceInk/Gu%C3%ADa%20de%20reinstalaci%C3%B3n%20de%20VoiceInk%20en%20una%20sola%20pasada.md), también [publicada en Craft](https://docs.craft.do/editor/d/ae0e2b12-b647-076b-76d4-4c88f0b04030/943ee821-bf49-9ea5-7e74-ceeda2335d4f), recoge los pasos y la especificación para que la próxima compilación avise de novedades sin instalar el binario oficial sobre este fork. Esa protección futura no se ha implementado ni compilado en este trabajo documental.
