---
report_id: rpt-94ac1d5f722b
title: Plan y validación de la versión ajustada de VoiceInk - 13 de noviembre de 2026
author: Codex
date: 2026-11-13
status: revisión adversarial resuelta; implementación delegada autorizada
source_session: 01a1d62f-ccfd-7c00-9e27-916a8c00d08a
implementation_model: gpt-6.1-terra
implementation_authorization: "Eme cambió expresamente la delegación a Terra 6.1 tras agotarse las cuotas de Gemini y Claude. Esta autorización sustituye la asignación inicial a Gemini del cuerpo histórico del plan."
implementation_handoff_receipt: file:///Users/eme/.local/state/voiceink-adjusted-release/2026-11-13/terra-handoff-source-freeze.json
craft_root_block_id: 6ade7957-4768-e5ff-ff8a-78187806b903
craft_url: https://docs.craft.do/editor/d/ae0e2b12-b647-076b-76d4-4c88f0b04030/9de84cfc-0aa9-37a9-fa39-8eafe216bb77
craft_publication_status: "pendiente de lectura completa; cuota compartida y pausa del destino"
---

# Plan y validación de la versión ajustada de VoiceInk - 13 de noviembre de 2026

Eme autoriza desarrollar, compilar e instalar la versión ajustada de VoiceInk. Codex y Claude Opus 5.5 planifican; Claude hace la revisión adversarial antes de implementar. La codificación y compilación pertenecen a Gemini Hydrogen o Carbon. El catálogo vivo confirma Gemini Hydrogen; Carbon no aparece. No se sustituye silenciosamente ninguno de los modelos elegidos.

La base de código es upstream 2.27 más los ajustes locales ya conservados y el prefijo Dictado preparado. Se mantiene Parakeet Ultra con VoiceInk Refine y los datos y configuraciones que Eme haya cambiado desde la revisión anterior. No se integra otro upstream durante esta entrega.

## Lista de ejecución

- [x] Leer el estado vivo de repositorio, instalación y proveedores.
- [x] Comprobar firma, helper, permisos, inicio automático y semántica de los registros antiguos.
- [x] Revisar este plan con Claude Opus 5.5 y resolver los hallazgos que impidan ejecutar con confianza. Dictamen inicial revise; resolución de los cinco hallazgos bloqueantes recogida abajo antes de autorizar código.
- [ ] Implementar y probar con Gemini Hydrogen. Motivo: revisión resuelta; ejecución delegada en preparación con los límites finales.
- [ ] Probar inferencia de Refine con una muestra sintética acotada y validar el artefacto final firmado. Motivo: depende del código candidato.
- [ ] Sustituir una sola vez la instalación, cuando esté inactiva, y comprobar operación y conservación. Motivo: depende de aceptación previa del artefacto.
- [ ] Confirmar las copias Markdown, SiYuan y Craft. Motivo: publicación mediante el plugin común y su cola persistente; conservar pendientes e identificadores.

## Premisas verificadas y descartadas

| Premisa | Evidencia actual | Consecuencia |
|---|---|---|
| La instalación activa ya está correctamente autorizada | API nativa consulta AXIsProcessTrusted, CGPreflightScreenCaptureAccess y AVCaptureDevice en cada lectura; los tres permisos aparecen concedidos. | No resetear permisos por rutina. |
| Se puede conservar la identidad entre compilaciones | App y helper tienen firma válida de Apple Development del mismo equipo; el requisito depende de certificado e identificador, sin cdhash. | Fijar el certificado existente y comprobar que el candidato satisface los requisitos actuales antes de sustituir. |
| Hay ocho filas de Launch Services | Solo la ruta final está launch-enabled; las otras siete están launch-disabled, dos además en Trash y una ya no existe. | No confundir filas históricas con aplicaciones activables ni repetir limpiezas para conseguir cero filas. |
| El inicio automático apunta a la ruta final | BTM registra la aplicación instalada, habilitada y permitida. | Conservar la ruta final evita una migración innecesaria del inicio automático. |
| make local es suficiente por defecto | Puede caer a firma ad hoc y exporta otra copia GPL a Downloads. | Usar firma explícita, compilación y staging privados; no ejecutar make run ni exportación incidental. |
| Un prompt español arreglará necesariamente las traducciones | No está demostrado. Hay español antes de Refine e inglés después; Refine usa un prompt fijo inglés y omite el prompt del modo. | Comparar instrucciones y probar comportamiento, no aceptar solo el cambio de texto del prompt. |
| La carga de CPU o memoria explica el idioma | No hay telemetría histórica suficiente para establecer esa causa. | No cambiar modelos, memoria o servicios basándose en esa hipótesis. |
| SiYuan sigue caído | Ahora responde; el publicador común es AIgility Report 0.4 y el destino está pausado por validación de padres canónicos. | Resolver el padre vivo y usar la cola; no repetir el diagnóstico antiguo ni reanudar globalmente un destino ajeno. |

Los recibos técnicos de este preflight se conservan en el [directorio privado de la entrega](file:///Users/eme/.local/state/voiceink-adjusted-release/2026-11-13/). Las premisas son observaciones fechadas, no sustituyen la lectura justo antes de instalar.

## Decisiones y alcance propuesto

### Refine configurable y conservación del idioma

Añadir un ajuste nativo visible para instrucciones de VoiceInk Refine en su tarjeta de AI Models o una hoja propia enlazada desde ella. Guardarlo mediante el mecanismo existente de preferencias y copias, con restablecimiento al valor predeterminado. Separar instrucciones de vocabulario y delimitar los datos; no usar entradas del diccionario como instrucciones.

Evaluar el prompt actual frente a una variante española explícita que conserve el idioma de cada fragmento y nunca traduzca. Prohibir que el modelo responda o ejecute el contenido dictado. Conservar nombres técnicos y fragmentos ingleses intencionales. Preparación y refinamiento deben recibir el mismo ajuste efectivo; no cambiar el repositorio ni los pesos del modelo.

Añadir una protección prudente ante español de entrada y salida predominantemente inglesa: devolver el texto previo al refinamiento cuando la evidencia sea clara, con diagnóstico de la decisión. No aplicar una clasificación agresiva a texto corto, código o mezcla de idiomas. La política, sus umbrales y sus excepciones deben estar probados. No afirmar que la clasificación de idioma conoce la intención del hablante.

El candidato debe permitir comprobar el prompt efectivo sin persistir transcripciones completas adicionales ni credenciales. Usar el contrato de diagnóstico e historial existente cuando proceda; no inventar otro almacén. Un proveedor Custom externo se descarta porque esta mejora debe permanecer dentro de VoiceInk.

### Marcas de pregunta, deletreo y autocorrección

Implementar interpretación acotada de marcas explícitas y pruebas positivas y negativas. Se propone abre pregunta / cierra pregunta y deletreo literal / fin deletreo, con normalización de mayúsculas y puntuación. El deletreo admite letras españolas y usa una grafía canónica del vocabulario solo cuando hay una coincidencia inequívoca.

La petición también menciona pregunta como aclaración aislada al final. Su soporte se evalúa en la revisión adversarial: solo se consume una marca aislada y claramente delimitada, nunca palabras dentro de frases como tengo una pregunta o la palabra pregunta. Si la regla no se puede especificar con ejemplos y contraejemplos claros, se conserva la forma delimitada y se documenta el alcance exacto.

Las marcas deben ser opcionales y configurables dentro de VoiceInk. Las expresiones ambiguas o el deletreo incompleto se conservan, sin eliminar texto ni adivinar letras. No ejecutar shell, interpretar código o convertir las marcas en comandos del sistema. Las instrucciones de autocorrección del refinador no sustituyen a un parser determinista para el deletreo delimitado.

No añadir reemplazos globales de pregunta o deletreo. Las reglas de diccionario ya aplicadas se conservan tal como estén al hacer el snapshot nuevo. No volver a importar el diccionario antiguo.

### Cabecera

Activar el cambio fuente ya probado:

```
Dictado:
Texto de la transcripción.
```

Un único salto entre cabecera y texto. Conservar los párrafos originales y verificar todos los métodos de entrega, normalización del tecleo y Auto Learn.

### Actualizaciones y anuncios

Mantener Dashboard. En LOCAL_BUILD, bloquear la actualización oficial en el servicio para todas las entradas: arranque, temporizadores, preferencias, menú, Ajustes y Companion. Ocultar un botón no basta. Conservar el comportamiento upstream fuera de la build local.

Sustituir las acciones incompatibles por información de versión y acceso al changelog. Mostrar la base upstream y la revisión local sin afirmar que el changelog oficial representa todas las diferencias del fork. Si no hay una comparación local verificable, enlazar el informe de cambios de esta entrega y la versión upstream exacta.

No añadir en esta entrega un agente que instale versiones automáticamente. El enlace informativo no debe descargar ni lanzar un instalador. Los anuncios siguen siendo informativos y su opción no puede habilitar la sustitución del fork. Conservar la preferencia actual de anuncios desactivados.

## Propiedad del trabajo y aislamiento

- Codex: especificación, aceptación, integración de cambios acotados, instalación y verificación.
- Claude Opus 5.5: revisión adversarial antes del código; volver a consultar los hallazgos de mayor impacto si la implementación cambia su premisa.
- Gemini Hydrogen: toda la codificación y compilación de la aplicación, pruebas y recibo del artefacto.
- Revisores auxiliares: solo lectura de firma, entorno y publicación; no implementan código de la aplicación.

El árbol principal permanece en main. Se conserva la fuente de partida y se prepara un checkout de tarea aislado por copia desde el commit, sin cambiar ramas ni utilizar las cuatro ediciones de documentación ajenas como material de implementación. Las ediciones ajenas permanecen intactas. Gemini entrega un parche o cambios limitados a los archivos declarados; Codex revisa e integra con pathspec explícito.

El staging, las pruebas y sus almacenes están en el directorio privado de la entrega. No se registran atajos de producción ni se abre una segunda aplicación GPL para probar. Se usan los identificadores CompanionTest ya existentes para pruebas que ejecuten la aplicación.

## Criterios de aceptación antes de instalar

1. Pruebas del prompt y configuración, límites de datos, conservación de idioma, marcas habladas y menciones literales. No aceptar una prueba que solo compruebe que existe una cadena de instrucciones.
2. Prueba real acotada del refinador con texto sintético: español, inglés intencional, mezcla con términos técnicos, preguntas, negaciones, cifras y nombres Craft/SiYuan/Fibery. Distinguir resultado del modelo de la protección posterior. No cargar otra pila ASR ni usar el corpus personal completo.
3. Pruebas de todas las rutas del actualizador local: ninguna inicia Sparkle o descarga oficial. La ruta normal upstream permanece disponible en su configuración.
4. Las comprobaciones de Companion, aislamiento, diccionario, formato y los recorridos afectados pasan. No ampliar a suites no relacionadas si ya existe evidencia suficiente.
5. Binario final firmado con certificado 375709853770E19939779DFA288D2BF8CD6F473D, equipo 5A7Y29F6D9, bundle ID de app com.prakashjoshipax.VoiceInk.GPL y helper com.prakashjoshipax.VoiceInk.GPL.RefineXPC.
6. App y helper satisfacen los requisitos de identidad extraídos de la instalación actual mediante codesign -R, con firma profunda y estricta válida.
7. Info.plist distingue la compilación nueva: propuesta ShortVersion 2.27 y Build 227.1 en app y helper. Build 227.1 es válido para CFBundleVersion; scripts/release.sh exige un entero y no se utiliza en esta entrega local.
8. Inventario y hashes del artefacto, configuración de compilación y pruebas enlazados. Un build fallido no se instala. No borrar dependencias o cachés compartidas ni autorizar globalmente macros nuevas.

## Instalación en una sola pasada

1. Leer justo antes el estado de grabación, transcripción, refinamiento e importación. Esperar a que esté inactivo; continuar trabajo independiente mientras Eme dicta.
2. Tomar copia consistente nueva de SQLite, preferencias y aplicación actual, con integridad y hashes. Incluir los cambios concurrentes desde el preflight. No restaurar filas de TCC.
3. Confirmar versión, firma y requisitos del artefacto ya aceptado. Conservar un único candidato final inmutable; ninguna compilación posterior durante la instalación.
4. Cerrar solo el proceso de VoiceInk de la ruta final. Preparar el reemplazo en el mismo volumen y sustituir la aplicación conservando recuperación del bundle anterior.
5. Mantener /Applications/VoiceInk-GPL-2.27.app como destino estable, con nueva Build 227.1. Registrar esa ruta y abrirla por ruta absoluta. No usar open -a ni resolver por nombre.
6. Consultar las filas Launch Services por identificador y flags. Desregistrar una sola vez únicamente una copia no final habilitada que se haya creado durante la tarea. No limpiar las siete filas históricas ya deshabilitadas.
7. Releer desde el proceso nuevo: ruta, versión/build, permisos efectivos, modo activo/default, diccionario, atajos, proveedores, inicio automático y ajustes. Conservar los tres permisos actuales. Solo si aparece un fallo real, diagnosticar su identidad y causa antes de una acción dirigida.
8. Confirmar captura, refinamiento y salida con evidencia del artefacto instalado, sin pegar texto de prueba en el trabajo de Eme ni fabricar una aprobación. Si macOS exige una autorización protegida nueva, indicarlo exactamente; no prometer automatizar Touch ID.
9. Si falla una condición de aceptación tras el cambio, detener acciones dependientes y restaurar el bundle comprobado por su ruta exacta. Preferencias y datos solo se restauran si la causa lo exige y preservando los dictados nuevos.

La comprobación de firma debe confirmar continuidad de permisos antes de instalar, pero no garantiza por sí sola la aceptación nativa de macOS. El éxito se declara tras las lecturas y pruebas efectivas, no al acabar xcodebuild.

## Revisión adversarial requerida

Claude debe intentar refutar: suficiencia del prompt, falsos positivos del guard de idioma, ambigüedad de pregunta/deletreo, orden de transformaciones, fallos de cancelación e inferencia, guardas incompletas de Sparkle, corrupción de datos por pruebas, mezcla de identidades GPL/CompanionTest, fallback de firma, actualización de helper y riesgos de swap/rollback.

Su entrega debe separar hallazgos que requieren corregir el plan, recomendaciones opcionales y premisas que ha comprobado leyendo las fuentes. Codex decide y documenta cada resolución antes de autorizar implementación.

## Resolución adversarial y orden de implementación

Claude Opus 5.5 revisó las fuentes y los recibos reales en una única inferencia, mediante proveedor firstParty. Su [revisión adversarial](file:///Users/eme/Developer/+PROJECTS/AIGILITY/Obsidian%20-%20Plugins%20-%20AIgility%20Dictation/+AI%20-%20Voice/+Voice%20Dictation/+VoiceInk/VoiceInk/Revisi%C3%B3n%20adversarial%20de%20VoiceInk%20ajustada%20-%2013%20de%20noviembre%20de%202026.md) emitió revise, con cinco hallazgos bloqueantes. La [verificación de modelo y evidencias](file:///Users/eme/.local/state/voiceink-adjusted-release/2026-11-13/adversarial/opus-adversarial/verification.json) acredita el resultado. El primer verificador rechazó una referencia de preflight que el encargo sí permitía; se corrigió y revalidó la misma respuesta, sin otra llamada al modelo.

Codex acepta los cinco cambios de especificación siguientes. La implementación queda autorizada solo con estos límites; cualquier imposibilidad material se comunica antes de cambiar la instalación.

| Hallazgo | Resolución elegida y evidencia de aceptación |
|---|---|
| F1. Actualizador | En LOCAL_BUILD no crear ni arrancar el controlador Sparkle. El delegado también rechaza todos los tipos de comprobación. Un Info.plist local seleccionado únicamente para el target de la app excluye SUFeedURL y SUPublicEDKey y desactiva comprobaciones e instalador; no se aplica el plist de la app al helper ni a paquetes. Companion rechaza checkForUpdates con 409 y la activación de comprobaciones automáticas con 422; menús y Ajustes ofrecen información local. No arrancar anuncios remotos en LOCAL_BUILD ni modificar claves SU* existentes en preferencias. La revisión formuló una premisa de protección ya existente; el plan inicial ya señalaba que esa protección faltaba. Se acepta el refuerzo técnico, no esa atribución. |
| F2. Compilación | Cambiar CURRENT_PROJECT_VERSION a 227.1 en el LocalBuild.xcconfig del árbol candidato; conservar MARKETING_VERSION 2.27, LOCAL_BUILD e identidades GPL. Usar xcodebuild directo con certificado explícito, sin make local, make run, make release ni exportar a Downloads. Comprobar ambos plist, firma, entitlements y requisitos antes de instalar. |
| F3. Prueba nativa | Elegir la variante CompanionTest: derivar el nombre de servicio local del bundle anfitrión y preparar en la copia de prueba el helper con ID ...GPL.CompanionTest.RefineXPC antes de firmarla. Producción sigue resolviendo ...GPL.RefineXPC. El harness de prueba usa el mismo constructor de petición, política y motor real de Refine, pesos fijados en solo lectura, sin descargas, sin historial o atajos de producción. Debe probarse la conexión XPC y no solo un proveedor simulado. |
| F4. Vuelta atrás | Prohibido modificar cualquier modelo o esquema SwiftData. Los ajustes nuevos se guardan en UserDefaults y campos opcionales de GeneralBackup. El diagnóstico usa el campo ya existente aiRequestSystemMessage con versión/hash de instrucciones y metadatos compactos, sin persistir el vocabulario completo ni transcripciones adicionales. Comprobar por diff que los modelos persistentes no cambian. |
| F5. Marcas habladas | Parser determinista después de palabras de activación y antes de la corrección fonética. Solo pares completos: abre pregunta/cierra pregunta y deletreo literal/fin deletreo. Los tramos resueltos se protegen frente a fonética y reemplazos y se comprueban tras Refine; si el modelo los altera, se devuelve el texto previo ya formateado. La marca pregunta aislada se excluye por ambigua. El parser no depende de SkipShortEnhancement y los casos incompletos, entre comillas o dentro de código conservan el texto. |

Resoluciones adicionales:

- F6: guard español a inglés solo con al menos ocho palabras útiles y probabilidades es/en de 0,8 o superiores, excluyendo vocabulario, URLs y código del cálculo. Mantener sin clasificación agresiva el texto corto, mixto o inglés intencional. Se prueban falsos positivos y negativos; un resultado inválido conserva el texto previo, no una traducción reparada por otro modelo.
- F7: un ajuste global de instrucciones, límite 4.096 caracteres; vacío equivale al valor predeterminado probado. Restablecer instrucciones originales escribe el prompt upstream exacto. El recomendado solo será predeterminado si la comparación real no degrada idioma, negaciones, cifras y nombres. No añadir el prompt a PreparationIdentity ni recargar pesos por editar instrucciones. Delimitar el texto dictado como datos y probar que órdenes como traduce esto o escribe un poema no se ejecutan.
- F8: la recuperación usa SQLite consistente y plist, nunca la exportación JSON simplificada que pierde isEnabled. No importar la referencia histórica de nueve modos. El baseline será el estado vivo inmediatamente anterior al swap, incluidos los dos modos actuales y sus identificadores, revisión de diccionario y atajos; si Eme lo cambia, se conserva su nuevo estado.
- F9: staging privado; consultar su registro tras compilar y desregistrar una vez únicamente si estuviera habilitado. No lanzar el candidato GPL. Conservarlo comprimido cuando no se use. Se mantienen las filas históricas deshabilitadas.
- F10: confirmar pesos locales de Refine y Parakeet antes y después, sin descargar. Medir primera inferencia y segunda en caliente con texto sintético en el harness aislado. Tras instalar, confirmar identidad y permisos del proceso real; no fabricar una captura ni pegar pruebas en el trabajo de Eme.
- F11: los scripts de prueba comprueban el PID y ruta de producción actuales, no la ruta obsoleta VoiceInk-GPL.app, y comparan que sus almacenes no hayan cambiado por la prueba.
- F12: registrar commit base, hash del parche, inventario del árbol fuente y configuración. El candidato que se instala debe coincidir con ese inventario y con el código integrado. No modificar ni volver a firmar el candidato final después de aceptarlo; las copias CompanionTest son artefactos distintos.
- F13: la cabecera mantiene el alcance ya autorizado de todas las rutas de pegado, incluido repetir desde historial. No hace falta otra confirmación para conservar ese alcance. Texto vacío o solo espacios no produce una cabecera huérfana; retirar líneas vacías iniciales sin destruir la sangría de la primera línea con contenido.

La comparación nativa se limita a una matriz representativa, serial y sintética: español, inglés intencional, mezcla técnica, negaciones/cifras, órdenes tratadas como datos y marcas resueltas. Incluir casos con vocabulario completo y sin vocabulario para separar el efecto de la longitud. Las decenas de variantes de puntuación y casos incompletos se cubren con pruebas deterministas, sin multiplicar todas las inferencias. No se convierte una mejora de latencia observada en una afirmación de causalidad sobre CPU o memoria histórica.

Comando de compilación fijado para Gemini, una vez que haya preparado los archivos locales y pasado las pruebas previas:

```
xcodebuild \
  -project "/Users/eme/.local/state/voiceink-adjusted-release/2026-11-13/source/VoiceInk.xcodeproj" \
  -scheme VoiceInk -configuration Release \
  -derivedDataPath "/Users/eme/.local/state/voiceink-adjusted-release/2026-11-13/DerivedData" \
  -xcconfig "/Users/eme/.local/state/voiceink-adjusted-release/2026-11-13/source/LocalBuild.xcconfig" \
  CODE_SIGN_IDENTITY=375709853770E19939779DFA288D2BF8CD6F473D \
  CODE_SIGNING_REQUIRED=YES CODE_SIGNING_ALLOWED=YES DEVELOPMENT_TEAM="" \
  CODE_SIGN_ENTITLEMENTS="/Users/eme/.local/state/voiceink-adjusted-release/2026-11-13/source/VoiceInk/VoiceInk.local.entitlements" \
  VOICEINK_WHISPER_FRAMEWORK_PATH="/Users/eme/Developer/_dependencies/whisper.cpp/build-apple/whisper.xcframework" \
  build
```

Si se reutiliza SourcePackages, se conserva la revisión del lockfile y no se actualizan paquetes ni autorizaciones de macros globales. El build local no usa scripts/release.sh, cuyo requisito de versión entera queda fuera del alcance.

## Copias de esta revisión del plan

La fuente editable es este Markdown. Se propaga a SiYuan en el padre espejo vivo del proyecto y a Craft mediante AIgility Report y su cola persistente, manteniendo report_id e identificadores de las copias. Si falla un destino se conserva su pendiente; no se declara verificado ni se escribe por defecto en Fibery.

Se reutilizan como antecedentes fechados el [informe de ajustes](file:///Users/eme/Developer/+PROJECTS/AIGILITY/Obsidian%20-%20Plugins%20-%20AIgility%20Dictation/+AI%20-%20Voice/+Voice%20Dictation/+VoiceInk/VoiceInk/Ajustes%20de%20dictado%20y%20refinamiento%20-%2013%20de%20noviembre%20de%202026.md) y la [guía de reinstalación](file:///Users/eme/Developer/+PROJECTS/AIGILITY/Obsidian%20-%20Plugins%20-%20AIgility%20Dictation/+AI%20-%20Voice/+Voice%20Dictation/+VoiceInk/VoiceInk/Gu%C3%ADa%20de%20reinstalaci%C3%B3n%20de%20VoiceInk%20en%20una%20sola%20pasada.md). El estado anterior de SiYuan y las cifras de diccionario de esos documentos no se tratan como estado actual.

La validez de CFBundleVersion se contrasta con la [referencia oficial de Apple](https://developer.apple.com/library/archive/documentation/General/Reference/InfoPlistKeyReference/Articles/CoreFoundationKeys.html).

