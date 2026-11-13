---
report_id: rpt-76786ff1ad62
title: Guía de reinstalación de VoiceInk en una sola pasada
author: Codex
date: 2026-11-13
status: guía operativa
future_update_controls: especificación pendiente de implementación
source_session: 01a1d62f-ccfd-7c00-9e27-916a8c00d08a
craft_root_block_id: 58fb237c-f1ee-4a83-d9a9-73ce494900d5
craft_url: https://docs.craft.do/editor/d/ae0e2b12-b647-076b-76d4-4c88f0b04030/943ee821-bf49-9ea5-7e74-ceeda2335d4f
---

# Guía de reinstalación de VoiceInk en una sola pasada

Guía operativa de Codex, verificada contra la instalación del 13 de noviembre de 2026. ID: rpt-76786ff1ad62. Los pasos se preparan para la siguiente actualización; este documento no ejecuta una compilación ni cambia ajustes. Las rutas y versiones son el snapshot de esa fecha y deben comprobarse antes de reutilizarlas.

[Markdown fuente](file:///Users/eme/Developer/+PROJECTS/AIGILITY/Obsidian%20-%20Plugins%20-%20AIgility%20Dictation/+AI%20-%20Voice/+Voice%20Dictation/+VoiceInk/VoiceInk/Gu%C3%ADa%20de%20reinstalaci%C3%B3n%20de%20VoiceInk%20en%20una%20sola%20pasada.md) · [Informe de la actualización aceptada](file:///Users/eme/Developer/+PROJECTS/AIGILITY/Obsidian%20-%20Plugins%20-%20AIgility%20Dictation/+AI%20-%20Voice/+Voice%20Dictation/+VoiceInk/VoiceInk/Actualizaci%C3%B3n%20de%20VoiceInk%20a%202.27%20-%2013%20de%20noviembre%20de%202026.md) · [Informe en Craft](https://docs.craft.do/editor/d/ae0e2b12-b647-076b-76d4-4c88f0b04030/331a359c-5c95-7b7c-a3b5-d9916ccb8294)

## Qué significa una sola pasada

Preparar la revisión de código, la copia de recuperación, las pruebas y un binario final firmado antes de sustituir la aplicación. Los permisos se conceden a ese binario final. Las pruebas aisladas pueden necesitar sus propios artefactos; no deben registrar ni reemplazar la identidad de producción.

Si la identidad de firma y las concesiones actuales ya coinciden, se conservan. Si macOS exige Touch ID o contraseña para una nueva concesión, esa autorización protegida puede requerir a Eme. El asistente puede dejar preparada la aplicación y el panel correcto, pero no debe prometer automatizar la confirmación del sistema.

## Evidencia que explica los problemas anteriores

La instalación 2.21 tenía firma ad hoc. Su designated requirement, la regla con la que macOS reconoce la identidad de una aplicación, era cdhash 13ac6becd0e240d17a7e5e9374e72936ddda2fd2. Al cambiar el ejecutable, ese requisito dejó de identificar la nueva aplicación.

La 2.27 aceptada utiliza el certificado Apple Development existente y un requisito basado en certificado e identificador. La firma es estable entre compilaciones compatibles que conserven esa identidad. El nombre visible versionado ayuda a reconocer la copia elegida en Ajustes; no sustituye la identidad de firma.

El 13 de noviembre, desactivar y activar una entrada de captura de pantalla dejó la concesión asociada al cdhash antiguo, aunque el registro indicaba auth_value=2. El permiso efectivo seguía fallando. La recuperación comprobada fue el reset dirigido de ScreenCapture para el identificador GPL y volver a añadir la aplicación final. El control de dispositivos no necesitó otro reset después de que Eme volviera a añadirla.

Fuentes: [permisos previos](file:///Users/eme/.local/state/voiceink-update/2026-11-13-01a1d62f/permisos-previos.json), [verificación de permisos de ese checkpoint](file:///Users/eme/.local/state/voiceink-update/2026-11-13-01a1d62f/verificacion-permisos-final.json) y [TN3127 de Apple](https://developer.apple.com/documentation/technotes/tn3127-inside-code-signing-requirements). El indicador de micrófono no determinado de ese checkpoint es histórico: después Eme concedió el permiso y el indicador pasó a concedido.

## 1. Tomar una referencia actual antes de tocar nada

Comprobar la rama del repositorio, el commit de partida, los cambios concurrentes y los remotos. El árbol principal permanece en main. Comparar el upstream elegido con los cambios locales y registrar la finalidad de cada fix que se conserve, adapte o retire. No retirar un ajuste solo porque genere un conflicto al integrar.

Identificar la ruta del ejecutable activo, versión, build, bundle identifier, firma, helper, directorio de datos, inicio automático y registros de Launch Services. No elegir una copia por su nombre o por open -a VoiceInk: se abre después la ruta absoluta del destino final.

Tomar un snapshot nuevo de modos, prompts, atajos, proveedores, modelos, diccionario, reemplazos e historial, usando solo metadatos necesarios. La comparación del 13 de noviembre conservó 9 modos; Eme dejó después 2 de forma deliberada, Parakeet Ultra por defecto y Refine. Una reinstalación futura debe respetar el estado que exista entonces, no restaurar automáticamente los 9 del snapshot anterior.

Antes de cerrar la aplicación, comprobar que no está grabando, transcribiendo, refinando o importando audio. Si está ocupada, terminar las tareas independientes de revisión y compilación sin interrumpirla.

## 2. Preparar y comprobar la recuperación

Guardar una copia de la aplicación anterior, preferencias y datos. Los almacenes SQLite necesitan una copia consistente: usar la copia de SQLite o copiar todos sus archivos con la aplicación cerrada, incluidos los WAL correspondientes. No basta con copiar únicamente el archivo principal de cada almacén.

Conservar los modelos, diccionario, grabaciones y recursos de apoyo existentes. No limpiar dependencias compartidas ni cachés de modelos como parte de la reinstalación. Las copias que contienen preferencias o descriptores de conexión permanecen protegidas y no se suben a Craft ni se imprimen.

Archivar las aplicaciones de recuperación en ZIP, comprobar CRC y hashes del ejecutable, Info.plist y CodeResources, y conservar una vía de restauración. Un ZIP no es una aplicación que Launch Services pueda elegir accidentalmente.

El snapshot de esta actualización conserva el [archivo de recuperación 2.21](file:///Users/eme/.local/state/voiceink-update/2026-11-13-01a1d62f/VoiceInk-GPL-2.21-restauracion.zip), el [archivo de la compilación 2.27](file:///Users/eme/.local/state/voiceink-update/2026-11-13-01a1d62f/VoiceInk-GPL-2.27-compilacion.zip) y el [recibo de copias](file:///Users/eme/.local/state/voiceink-update/2026-11-13-01a1d62f/copias-aplicacion.json).

## 3. Revisar, probar y firmar antes de instalar

Conservar los invariantes de esta instalación:

- Aplicación: com.prakashjoshipax.VoiceInk.GPL.
- Helper: com.prakashjoshipax.VoiceInk.GPL.RefineXPC, con identidad propia dentro del espacio GPL.
- Datos bajo la [raíz GPL de Application Support](file:///Users/eme/Library/Application%20Support/com.prakashjoshipax.VoiceInk.GPL) y las preferencias GPL, sin migrarlas a otra identidad.
- Nombre exterior versionado; ejecutable y productos internos compatibles con el proyecto.
- Atajos, modos, prompts, modelo de transcripción, refinamiento, diccionario y marcas de onboarding conservados. Reiniciar el onboarding puede limpiar modos y no es una solución de permisos.

Elegir y probar la identidad de firma existente antes de la compilación final. No aceptar una caída silenciosa a firma ad hoc si el objetivo es mantener continuidad de permisos. No cambiar globalmente el acceso del llavero para resolver un fallo sin diagnosticarlo.

Pasar las pruebas que cubren los cambios: integración de Companion, aislamiento de datos, atajos y pegado, formatos y puntuación, esquema y copias, proveedores y modelos. Usar identidades CompanionTest y datos aislados para las pruebas. Compilar el binario final firmado, comprobar versión e identificadores de aplicación y helper y verificar la firma profunda y estricta.

Ejemplo de lectura para el artefacto validado el 13 de noviembre; en la siguiente actualización hay que usar la ruta del nuevo artefacto:

```
codesign --verify --deep --strict "/Applications/VoiceInk-GPL-2.27.app"
codesign -d -r- --verbose=4 "/Applications/VoiceInk-GPL-2.27.app" 2>&1
```

Si esta comprobación obliga a cambiar código o firma, resolverlo antes de instalar y antes de pedir permisos. Véanse la [configuración local](file:///Users/eme/Developer/+PROJECTS/AIGILITY/Obsidian%20-%20Plugins%20-%20AIgility%20Dictation/+AI%20-%20Voice/+Voice%20Dictation/+VoiceInk/VoiceInk/LocalBuild.xcconfig), el [Makefile](file:///Users/eme/Developer/+PROJECTS/AIGILITY/Obsidian%20-%20Plugins%20-%20AIgility%20Dictation/+AI%20-%20Voice/+Voice%20Dictation/+VoiceInk/VoiceInk/Makefile) y la [procedencia del código aceptado](file:///Users/eme/.local/state/voiceink-update/2026-11-13-01a1d62f/procedencia-fuente.json).

## 4. Retirar conflictos de versiones y registros exactos

Con la recuperación ya comprobada y la aplicación inactiva, cerrar únicamente el proceso de la instalación que se va a reemplazar. Mantener intactos los procesos de otras aplicaciones y las pruebas de otros agentes.

Revisar las copias con exactamente el mismo bundle identifier GPL: instalación anterior, exportación de Downloads, productos de compilación y aplicaciones sueltas de recuperación. Comprobar su ruta e identidad antes de actuar. Las builds CompanionTest tienen otro identificador y no se retiran por coincidencia de nombre.

Desregistrar únicamente las rutas confirmadas con lsregister -u. La herramienta está en la [ruta de Launch Services](file:///System/Library/Frameworks/CoreServices.framework/Frameworks/LaunchServices.framework/Support/lsregister). Registrar después el destino final con lsregister -f y abrirlo por su ruta absoluta. No hacer una recuperación global de Launch Services.

Después de verificar los ZIP, retirar las copias sueltas conflictivas de forma recuperable para que no se vuelvan a registrar. Conservar la evidencia de qué ruta se retiró y por qué. El [recibo de registros de la actualización](file:///Users/eme/.local/state/voiceink-update/2026-11-13-01a1d62f/registros-aplicacion.json) identifica las rutas concretas desregistradas; es evidencia histórica, no una lista que deba ejecutarse ciegamente en la próxima versión.

## 5. Sanear solo una concesión obsoleta, antes de autorizar

Instalar el artefacto final una sola vez en su ruta definitiva y comprobar su firma. Antes de la primera autorización, determinar si el permiso existente pertenece a la identidad nueva o sigue asociado al binario anterior.

Si el certificado y el requisito ya coinciden y el permiso es efectivo, conservar la concesión. No resetearla por rutina.

Si hay una concesión de captura de pantalla ligada al csreq anterior, la receta que funcionó fue:

1. Mantener cerrada la aplicación final mientras se sanea la entrada.
2. Ejecutar el reset dirigido a ScreenCapture y al identificador exacto GPL.
3. Retirar la entrada antigua que corresponda y volver a añadir expresamente la aplicación de la ruta final desde Ajustes.
4. Conceder una sola vez lo que macOS solicite y reiniciar el mismo binario si el sistema lo requiere.
5. Volver a comprobar permiso efectivo e identidad; no conformarse con que una casilla figure activada.

Este es el comando concreto usado en esa recuperación. Es una operación condicional para una reinstalación futura con concesión obsoleta; no se ejecuta ahora:

```
/usr/bin/tccutil reset ScreenCapture com.prakashjoshipax.VoiceInk.GPL
```

En macOS 27 el panel de Accessibility puede mostrarse como Control de dispositivos y acceso a datos. Seleccionar la aplicación final por su ruta y versión, evitando las entradas antiguas. En esta actualización bastó volver a añadirla para ese control; no fue necesario resetear Accessibility.

Desactivar y activar la misma entrada no saneó el csreq antiguo en la prueba observada. Repetir el toggle no sustituye comprobar la identidad y reconstruir la concesión que está obsoleta. No editar TCC.db ni restaurar filas de permisos desde una copia de seguridad.

## 6. Aceptar la instalación sin volver a compilar

Confirmar después del último arranque:

- Proceso desde la ruta final, versión y build correctos, firma válida e identidad estable.
- Control y captura de pantalla efectivos; inicio automático apuntando al destino final.
- Datos y ajustes comparados con el snapshot recién tomado, conservando los cambios deliberados que Eme haya hecho después.
- Captura, transcripción y refinamiento funcionales. Usar audio sintético para pruebas aisladas o metadatos de un dictado normal de Eme, sin leer ni publicar su texto.
- Pegado y atajos en los destinos que se hayan probado expresamente, con el alcance de la comprobación anotado.

La captura real utiliza AUHAL. En un checkpoint, AVCaptureDevice decía micrófono no determinado mientras la captura funcionaba; posteriormente el usuario concedió también ese permiso y el indicador cambió, como confirma el [estado posterior de permisos, 13 de noviembre a las 20:53 UTC](file:///Users/eme/.local/state/voiceink-tuning/2026-11-13-01a1d62f/estado-actual-metadatos.json). Una discrepancia aislada del indicador no justifica reinstalar, resetear el micrófono ni reiniciar onboarding si la captura real está verificada.

Las dos capturas reales posteriores al arranque de 2.27 quedaron comprobadas sin iniciar otra grabación. Sus metadatos están en el [recibo de aceptación](file:///Users/eme/.local/state/voiceink-update/2026-11-13-01a1d62f/production-recording-acceptance-metadata.json); no se necesitan transcripciones personales para aceptar este recorrido.

Si algo falla, conservar el mismo artefacto y separar causa de firma, permiso, ruta activa, dato o modelo. Si finalmente se modifica el binario firmado, el proceso vuelve a la validación anterior a la autorización: ya no es el mismo artefacto final.

## 7. Requisito para la próxima compilación: avisos compatibles con el fork

Esta sección especifica trabajo futuro autorizado para la siguiente compilación. No está implementado por esta guía y no se recompila hoy.

El dashboard puede permanecer. Los controles Automatically Check for Updates, Check for Updates y Show Announcements no deben abrir una ruta que descargue o instale la distribución oficial sobre esta instalación personalizada.

Estado del código revisado: [UpdaterViewModel](file:///Users/eme/Developer/+PROJECTS/AIGILITY/Obsidian%20-%20Plugins%20-%20AIgility%20Dictation/+AI%20-%20Voice/+Voice%20Dictation/+VoiceInk/VoiceInk/VoiceInk/App/Updates/UpdaterViewModel.swift) inicia Sparkle y no contiene una protección LOCAL_BUILD. La comprobación manual sigue disponible aunque las automáticas estén desactivadas. [SettingsView](file:///Users/eme/Developer/+PROJECTS/AIGILITY/Obsidian%20-%20Plugins%20-%20AIgility%20Dictation/+AI%20-%20Voice/+Voice%20Dictation/+VoiceInk/VoiceInk/VoiceInk/Features/Settings/Views/SettingsView.swift) expone los controles. [AnnouncementsService](file:///Users/eme/Developer/+PROJECTS/AIGILITY/Obsidian%20-%20Plugins%20-%20AIgility%20Dictation/+AI%20-%20Voice/+Voice%20Dictation/+VoiceInk/VoiceInk/VoiceInk/Infrastructure/RemoteConfig/AnnouncementsService.swift) obtiene JSON y muestra banners con un enlace; no tiene instalador propio. No se ha ejecutado una actualización oficial para probar estos controles.

La protección de la build local debe estar en el servicio y cubrir todas las entradas: inicio, temporizadores, cambios de preferencias, menú, Ajustes y acciones de [Companion](file:///Users/eme/Developer/+PROJECTS/AIGILITY/Obsidian%20-%20Plugins%20-%20AIgility%20Dictation/+AI%20-%20Voice/+Voice%20Dictation/+VoiceInk/VoiceInk/VoiceInk/Infrastructure/SystemIntegration/Companion/CompanionAPIService.swift). Ocultar solo un botón deja otras rutas activas. No se debe confiar en que una firma o un identificador incompatible frenen más tarde el reemplazo.

Opciones compatibles con la petición de Eme:

- Retirar u ocultar en la build local los controles de actualización oficial y mantener el resto del dashboard. Es la variante más acotada.
- Reutilizarlos como avisos de nuevas versiones y un changelog comparativo: versión upstream, versión del fork, diferencias y ajustes locales que necesitan revisión. La acción abre información o prepara una revisión, sin descargar ni instalar la aplicación oficial.
- Añadir un hook de IA revisado que analice fuentes y diferencias y produzca una propuesta verificable. La propuesta no ejecuta código, instala aplicaciones, modifica permisos ni inicia otra compilación automáticamente. El contenido remoto se trata como datos y no como autorización de acciones.

La opción recomendada es el aviso con changelog comparativo y una revisión explícita de diferencias. El hook de IA puede añadirse después si aporta una mejora comprobable. Un canal futuro que distribuya el fork requeriría sus propios artefactos compatibles y verificados; el feed oficial por sí solo no satisface ese requisito.

Criterios de aceptación para esa futura implementación:

- En LOCAL_BUILD no se inicia un ciclo de descarga o instalación oficial desde ninguna de las entradas citadas.
- Los controles informativos no llaman al instalador ni reactivan temporizadores de actualización oficial.
- Los anuncios no ofrecen una acción de actualización que sustituya el fork.
- El changelog identifica las versiones comparadas y conserva el inventario de ajustes pendientes de revisar.
- El comportamiento normal de las builds upstream se mantiene separado y sus pruebas no contaminan datos o atajos de producción.
- Una nueva revisión y compilación local siguen la preparación, firma y autorización de esta guía.

## Publicación y mantenimiento de esta guía

El Markdown dentro del proyecto es la fuente editable y Craft es su copia comprobada. Se conserva un report_id estable y un recibo con el identificador nativo, ubicación y hashes para su incorporación al manifiesto único de enso-report.

SiYuan queda pendiente como tercera copia cuando vuelva a estar operativo. El fallo documentado es el cierre del kernel al vencer el plazo de arranque de la interfaz a los 300 segundos. Esta tarea documental no cambia su configuración, sincronización, índices ni arranque.

Antes de actualizar una copia se releen el Markdown y la copia remota. Si hay una edición remota no registrada o una entrega de resultado desconocido, se reconcilia antes de repetir. Los cambios del procedimiento se anotan con fecha y evidencia; una receta histórica no sustituye comprobar la instalación actual.
