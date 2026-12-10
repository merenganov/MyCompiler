# Informe final — fase de generación y ejecución TM

Fecha: 6 de diciembre de 2026. Rama local: `compiladorfinal`.

## Estado inicial y especificación

El proyecto ya tenía lexer, parser descendente recursivo, análisis semántico, AST anotado, tabla de símbolos e IDE Tkinter. Al inicio, los botones “Intermedio” y “Ejecutar” aún eran marcadores de posición. El árbol semántico se conserva como copia del AST original y las direcciones de memoria se guardan en las anotaciones de identificadores. El archivo de referencia Tiny estaba dentro del ZIP preexistente `recursos/tiny-master (1) (1).zip`; no se modificó.

La implementación sigue la especificación académica: las salidas `.ci` y `.tm` parten por separado del árbol validado, el simulador recibe el `.tm` real, y el código TM debe verse claramente separado del código intermedio. La rama de trabajo estaba limpia salvo el ZIP no rastreado; los cambios quedan locales y no hubo push ni merge.

## Componentes implementados

- `IDE/core/code_emitter.py` escribe instrucciones RO/RM, comentarios, posiciones consecutivas y saltos con desplazamiento relativo a PC; reserva y parchea posiciones.
- `IDE/core/code_generator.py` traduce declaraciones inicializadas, asignación, constantes, identificadores, operaciones aritméticas, operadores relacionales/lógicos, incrementos, `if`/`else`, `while`, `do`/`while`, `do`/`until`, `cin` y `cout`.
- `IDE/core/intermediate_code.py` genera código de tres direcciones con temporales simbólicos y etiquetas desde el mismo AST semántico. El `.ci` no es entrada del simulador.
- `IDE/core/tm_runner.py` carga instrucciones desde texto o archivo `.tm` y ejecuta `LDC`, `LD`, `ST`, `LDA`, operaciones aritméticas, `IN`, `OUT`, saltos condicionales y `HALT`. Detecta datos insuficientes, entradas inválidas, accesos de memoria, división por cero y ciclos que exceden un millón de pasos.
- `IDE/ui/ide_window.py` recompila el texto actual por lexer/parser/semántica, invalida salidas anteriores, persiste `.tm`/`.ci` y ejecuta el archivo `.tm`. `IDE/ui/panels.py` expone una pestaña independiente “Código TM”.
- `IDE/build_grupo2_examples.py` regenera los artefactos de ejercicios.
- `IDE/test_tm_backend.py` verifica backend, casos de error, salidas y ejecución de archivos.

## Memoria, registros y saltos

Se conservaron los registros de la referencia: `AC=0`, `AC1=1`, `GP=5`, `MP=6`, `PC=7`. Cada variable se direcciona por su valor `address` semántico con base `GP`. La tabla asigna direcciones únicas globales, de modo que identificadores sombreados no colisionan. Los temporales del generador usan desplazamientos negativos relativos a `MP`. Los saltos condicionales y absolutos se parchean a una dirección de instrucción y se convierten con `destino - (emisión + 1)`.

## Decimales

La implementación base de Tiny guarda enteros. El compilador representa los valores reales como punto fijo con escala 1000, incluyendo promociones, suma/resta, multiplicación, división y comparaciones mixtas. El simulador integrado lee entradas reales y presenta salidas decimales por medio de comentarios asociados a las instrucciones `IN` y `OUT`. La precisión es de tres decimales; valores grandes pueden exceder el rango de una implementación C con celdas enteras. El TM C original ignora las anotaciones de I/O real, por lo que solo el simulador incluido presenta reales en formato decimal.

## Programas Grupo 2

Los ejemplos se guardan en `IDE/samples/grupo2/`. Cada ejercicio incluye `.txt`, `.tm`, `.ci`, `.in`, `.expected.txt`, `.result.txt` y `.status.txt`.

| Ejercicio | Léxico | Sintaxis | Semántica | Generación TM | Ejecución TM | Resultado |
| --- | --- | --- | --- | --- | --- | --- |
| 1. Promedio | OK | OK | OK | OK | OK | Matrícula 123456; promedio 86 |
| 2. Temperatura | OK | OK | OK | OK | OK | `80→60`, `100→65`, `90→62.5`, `0→40`; `−5→−1` |
| 3. Impuestos | OK | OK | OK | OK | OK | Impuesto 286; total 886 para precio 600 |
| 4. Llamadas | OK | OK | OK | OK | OK | 10.62, 2.16, 0, 0; total 12.78 |
| 5. Vinos | OK | OK | OK | OK | OK | Totales por año y tipo; máximo tipo 2 en 2023 con 350 L |

Los resultados de la tabla se obtuvieron ejecutando los `.tm` guardados. Los programas no tienen valores de salida precalculados dentro del generador.

## Pruebas y regresiones

- `python -m unittest test_tm_backend -v`: 14 pruebas aprobadas; incluye 34 casos de programas generales y escenarios específicos para los cinco ejercicios, límites de impuestos, años con cero producción, empate máximo, datos decimales y 51 llamadas locales.
- `python build_grupo2_examples.py`: cinco ejemplos aprobados desde los archivos `.tm`.
- `python -m py_compile ...`: módulos compilados sin errores de sintaxis.
- `python test_persona1.py`: código de salida 0.
- `python -m unittest test_persona2 test_semantic_integration -v`: 103 pruebas con 6 fallas y 1 error, coincidentes con la línea base. Las fallas preexistentes incluyen expectativas de división entera, registro de líneas, incrementos, un formato de `while` y vistas semánticas.

## Interfaz y evidencia de segunda fase

La ventana real `IDE/main.py` cargó y ejecutó los cinco fuentes de Grupo 2 sucesivamente mediante el selector nativo. Los controles y vistas de análisis (editor numerado, léxico, sintáctico, semántico, AST/árboles, tabla, CI, TM) se inspeccionaron con los ejercicios 1 y 5; los cinco botones de ejecución recompilaron su fuente y ejecutaron el TM nuevo. Resultados GUI: promedio `24680, 8` (47 pasos), temperatura `50` (25), impuestos `236.5, 737.5` (42), llamadas `7.59, 1.68, 0, 9.27` (205), vinos diez salidas esperadas (241). Se comprobó error TM por entradas insuficientes y se alternó a tema claro, donde quedó la ventana. Después de cargar otra fuente, hay que volver a pulsar los botones de análisis para renovar esos paneles. En este cierre se provocó y observó un error léxico (`@`) desde el editor. También se había observado en GUI un error de ejecución por entradas insuficientes. Queda pendiente la evidencia visual del error semántico y del rechazo de TM obsoleto; las pruebas automatizadas cubren fallos léxicos, sintácticos y semánticos y la invalidación de archivos. No se guardaron capturas.

## Cómo probar los ejemplos

Desde `IDE/`, ejecutar `python build_grupo2_examples.py` para regenerar archivos y repetir los datos de referencia. En el IDE, abrir `IDE/samples/grupo2/ejercicio_0X_*.txt`, usar “Intermedio” para ver el `.ci`, la pestaña “Código TM” para ver las instrucciones y “Ejecutar” para compilar el texto actual, solicitar datos y correr el `.tm` recién generado. En el ejercicio 4, el tipo de llamada se representa con `1=Internacional`, `2=Nacional`, `3=Local`; el contador de llamadas locales aplica la exención de 50 solo a las llamadas locales.

## Pendientes y limitaciones

- El ejercicio 2 implementa la estructura selectiva solicitada con validación `sonidos >= 0`; la rama inválida imprime el centinela `-1`, dado que `cout` no admite texto en el lenguaje.
- El simulador C original usa I/O entero y no lee los comentarios de punto fijo. Se validó la ejecución TM estándar con `TM.C` compilado; sus salidas reales aparecen en bruto con escala 1000. El ejecutable DOS original no arranca en Windows actual.
- La escala real conserva hasta tres decimales y algunas operaciones truncan. Para el ejercicio 2, el TM C original produjo valores crudos 60000, 65000, 62500 y 40000 para los casos válidos; −5 produjo el entero −1. El runner Python usa enteros de precisión arbitraria; el C de referencia emplea `int` de rango finito.
- Permanecen 6 fallas y 1 error preexistentes en pruebas semánticas/integración. La causa raíz y el alcance de cada una se enumeran en `AUDITORIA_FASE2.md`. No se alteraron parser ni analizador en esta segunda fase.
- No se hizo push ni merge; la rama `compiladorfinal` y los recursos/backups se conservaron. Para la revisión, seguir `GUIA_DEMOSTRACION_GRUPO2.md`.
