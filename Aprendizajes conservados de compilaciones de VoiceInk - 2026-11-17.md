---
title: Aprendizajes conservados de compilaciones de VoiceInk
fecha: 2026-11-17
autor: Codex
estado: Comprobación de fuentes y retirada acotada de derivados
report_id: rpt-01eabce7360d
report_siyuan: "[SiYuan](siyuan://blocks/20261117003338-cwu241f)"
---

Este documento conserva aprendizajes de los ensayos del 13 y 14 de noviembre de 2026 antes de retirar objetos reconstruibles. Describe evidencia histórica y comprobaciones del 17 de noviembre; los intentos antiguos no establecen instrucciones actuales ni acreditan una nueva compilación.

## Fuente y versión conservadas

La [fuente del proyecto](./) sigue en su repositorio independiente, en la rama principal. La revisión integrada `c1bdc313d7a478a2bcba9566a67771e7f6e71bee` continúa disponible localmente y es antecesora del estado actual. El [recibo de integración](file:///Users/eme/.local/state/voiceink-adjusted-release/2026-11-13/integration-receipt.json) relaciona 25 archivos integrados con el árbol compilado y el ejecutable candidato.

La [aceptación de la instalación](VoiceInk%20ajustada%20-%20Instalación%20y%20validación%20-%2014%20de%20noviembre%20de%202026.md) conserva los resultados de la versión 2.27, compilación 227.1. La [aplicación instalada](file:///Applications/VoiceInk-GPL-2.27.app), el candidato, los productos finales, las fuentes de paquetes y sus repositorios permanecen como unidades de desarrollo y ejecución. Esta limpieza no reinstala ni reinicia la aplicación.

## Fallos que conservan información útil

El [primer intento de compilación](file:///Users/eme/Developer/_tmp/voiceink-update-20261113-01a1d62f/release-build-attempt1-macro-gate.log) terminó con el mensaje de que la macro `MLXHuggingFaceMacros` debía habilitarse antes de usarse. El problema ocurre en una dependencia de Swift, antes de obtener una aplicación final. Conviene conservar el nombre de la macro, la dependencia y ese punto de fallo al diagnosticar una compilación; borrar todos los paquetes o alterar permisos globales no se deriva de ese mensaje.

El [segundo intento](file:///Users/eme/Developer/_tmp/voiceink-update-20261113-01a1d62f/release-build-attempt2-cwd-moved.log) registra rutas antiguas bajo `Developer/projects` y termina con `unable to spawn process` para clang. El nombre histórico del registro menciona un directorio de trabajo movido. La lectura actual conserva ambas observaciones sin presentar ese nombre como prueba suficiente de la causa. Antes de interpretar ese fallo como ausencia del compilador, hay que contrastar el ejecutable, el directorio de trabajo y las rutas que conserva el proceso durante una reorganización.

Los [registros de la compilación final](file:///Users/eme/Developer/_tmp/voiceink-update-20261113-01a1d62f/release-build.log), el [registro de firma](file:///Users/eme/.local/state/voiceink-update/2026-11-13-01a1d62f/build-signing-receipt.json) y la aceptación posterior permiten separar intentos fallidos, productos compilados e instalación. Conservar sus resultados evita necesitar todos los objetos intermedios para comprender qué ocurrió.

## Receta para reconstruir derivados

El [Makefile del proyecto](Makefile) conserva la receta real de `make local`: `xcodebuild` sobre el proyecto y esquema VoiceInk, configuración Release, `LOCAL_DERIVED_DATA`, configuración local de firma, framework de whisper y condiciones de compilación. La [configuración de compilación](LocalBuild.xcconfig) y las [fuentes de pruebas](Tests/VoiceInkTests) permanecen junto al código.

La recuperación funcional de los objetos retirados consiste en volver a compilar las fuentes retenidas con esa receta y las dependencias conservadas. No se promete reproducir cada byte, fecha o identificador de un objeto antiguo, ni se ejecuta ahora la receta: `make local` también prepara productos y puede copiarlos a Descargas. Una reconstrucción futura debe utilizar un directorio aislado y comprobar su versión antes de cualquier instalación.

El [descriptor nativo de Xcode](file:///Users/eme/.local/state/voiceink-adjusted-release/2026-11-13/DerivedData/info.plist) identifica el proyecto usado por ese árbol de DerivedData. Las carpetas Products y SourcePackages tienen funciones distintas de los objetos intermedios y quedan conservadas.

## Criterio de la operación de Scaffold

La retirada sólo selecciona archivos de al menos 1 MiB dentro de Intermediates, ModuleCache o SDKExplicitPrecompiledModules de ese árbol concreto. Exige una cabecera real Mach-O de tipo objeto relocatable o una cabecera Clang de árbol sintáctico precompilado; la extensión del archivo no basta. Un objeto relocatable contiene código preparado para enlazarse en un producto posterior. Un precompilado de Clang conserva resultados de analizar cabeceras y puede reconstruirse a partir de ellas.

El adaptador conserva el commit fuente, esta síntesis y la receta mediante sus hashes. Mide los bytes privados APFS antes de retirar cada archivo, rechaza modelos, controles, enlaces, ACL y atributos de usuario, comprueba consumidores y vuelve a leer el contenido después de capturar el archivo en un nombre privado. Si aparece un cambio concurrente o se pierde el resultado, conserva lo capturado y registra un estado desconocido sin repetir la retirada.

La evidencia de ejecución quedará en el [plan de objetos reconstruibles](file:///Users/eme/Developer/%2BPROJECTS/OS/OS%20-%20Almacenamiento,%20Sync,%20Versiones/recovery/Scaffold%20-%20VoiceInk%20objetos%20reconstruibles%20-%20plan%20-%202026-11-17.json) y su [recibo de lectura posterior](file:///Users/eme/Developer/%2BPROJECTS/OS/OS%20-%20Almacenamiento,%20Sync,%20Versiones/recovery/Scaffold%20-%20VoiceInk%20objetos%20reconstruibles%20-%20recibo%20-%202026-11-17.json). Hasta que ese recibo exista y confirme el resultado, este documento no acredita una retirada. Las diferencias de espacio libre global no se atribuyen a agentes sin la medición correspondiente.
