---
report_id: rpt-94ac1d5f722b
title: Plan y validación de la versión ajustada de VoiceInk - 13 de noviembre de 2026
author: Codex
date: 2026-11-13
status: plan propuesto; revisión adversarial previa a implementación
source_session: 01a1d62f-ccfd-7c00-9e27-916a8c00d08a
---

# Plan y validación de la versión ajustada de VoiceInk - 13 de noviembre de 2026

Eme autoriza desarrollar, compilar e instalar la versión ajustada de VoiceInk. Codex y Claude Opus 5.5 planifican; Claude hace la revisión adversarial antes de implementar. La codificación y compilación pertenecen a Gemini Hydrogen o Carbon. El catálogo vivo confirma Gemini Hydrogen; Carbon no aparece. No se sustituye silenciosamente ninguno de los modelos elegidos.

La base de código es upstream 2.27 más los ajustes locales ya conservados y el prefijo Dictado preparado. Se mantiene Parakeet Ultra con VoiceInk Refine y los datos y configuraciones que Eme haya cambiado desde la revisión anterior. No se integra otro upstream durante esta entrega.

## Lista de ejecución

- [x] Leer el estado vivo de repositorio, instalación y proveedores.
- [x] Comprobar firma, helper, permisos, inicio automático y semántica de los registros antiguos.
- [ ] Revisar este plan con Claude Opus 5.5 y resolver los hallazgos que impidan ejecutar con confianza. Motivo: revisión aún no enviada al cerrar esta primera versión del plan.
- [ ] Implementar y probar con Gemini Hydrogen. Motivo: depende de la revisión adversarial.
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

## Copias y referencias

La fuente editable es este Markdown. Se propaga a SiYuan en el padre espejo vivo del proyecto y a Craft mediante AIgility Report y su cola persistente, manteniendo report_id e identificadores de las copias. Si falla un destino se conserva su pendiente; no se declara verificado ni se escribe por defecto en Fibery.

Se reutilizan como antecedentes fechados el [informe de ajustes](file:///Users/eme/Developer/+PROJECTS/AIGILITY/Obsidian%20-%20Plugins%20-%20AIgility%20Dictation/+AI%20-%20Voice/+Voice%20Dictation/+VoiceInk/VoiceInk/Ajustes%20de%20dictado%20y%20refinamiento%20-%2013%20de%20noviembre%20de%202026.md) y la [guía de reinstalación](file:///Users/eme/Developer/+PROJECTS/AIGILITY/Obsidian%20-%20Plugins%20-%20AIgility%20Dictation/+AI%20-%20Voice/+Voice%20Dictation/+VoiceInk/VoiceInk/Gu%C3%ADa%20de%20reinstalaci%C3%B3n%20de%20VoiceInk%20en%20una%20sola%20pasada.md). El estado anterior de SiYuan y las cifras de diccionario de esos documentos no se tratan como estado actual.

La validez de CFBundleVersion se contrasta con la [referencia oficial de Apple](https://developer.apple.com/library/archive/documentation/General/Reference/InfoPlistKeyReference/Articles/CoreFoundationKeys.html).

