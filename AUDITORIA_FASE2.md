# Auditoría de segunda fase — compilador Grupo 2

Fecha: 6 de diciembre de 2026. Rama verificada: `compiladorfinal`.

## Dictamen

El flujo de compilación TM está listo para una revisión académica controlada: se recompilaron los cinco fuentes, se generaron `.tm` y `.ci` desde sus AST semánticos y se ejecutaron los `.tm` guardados tanto con el simulador integrado como con una compilación local del `TM.C` original. Además, se cargaron y ejecutaron los cinco ejemplos en la GUI real. Las limitaciones conocidas son la precisión fija de tres decimales y el rango entero de la TM C original. En el cierre se añadió al ejercicio 2 la selección solicitada: valida `sonidos >= 0`; la rama inválida usa `-1` como centinela numérico.

No se modificaron el parser ni el analizador semántico durante esta fase. Se corrigió únicamente el tipo de `anioMaximo` en el ejemplo de vinos, que era un error real: el año se trataba como `real` y el simulador C imprimía `2026000` en vez de `2026`.

## 1. Auditoría de las 103 pruebas semánticas preexistentes

La ejecución de `python -m unittest test_persona2 test_semantic_integration -v` tiene 6 fallas y 1 error. El registro completo del comando está en `tmp/audit/existing-tests.txt`. Son las mismas discrepancias conocidas en la línea base y no se cambiaron pruebas para obtener un resultado favorable.

| Archivo y prueba | Esperado | Obtenido | Causa y clasificación | Impacto en Grupo 2 | Impacto en TM |
| --- | --- | --- | --- | --- | --- |
| `test_persona2.py` — `test_while_with_single_statement_body_is_supported` (error) | Aceptar `while (...) instrucción;` sin llaves | `SyntaxError`: el parser busca `end` y encuentra `}` | El parser vigente admite cuerpo entre llaves o `do ... end`. La prueba espera una variante de gramática no implementada. No es regresión del backend; es una expectativa desactualizada respecto de la gramática actual. | Ninguno: los ejercicios 4 y 5 usan llaves. | El generador admite las formas válidas del AST; no puede emitir un AST que el parser rechaza. |
| `test_persona2.py` — `test_declared_and_undeclared_identifier_usage` | Líneas de uso `[2, 3, 4]` | `[2, 3, 3, 4]` | La tabla agrega cada aparición del identificador; dos usos en la línea 3 quedan repetidos. La prueba espera deduplicación por línea, pero el comportamiento actual registra ocurrencias. Discrepancia prueba/contrato por aclarar; no afecta cálculo. | Ninguno para las salidas de los cinco ejemplos. | Ninguno; las direcciones de símbolo son únicas y válidas. |
| `test_persona2.py` — `test_integer_division_produces_real_and_records_promotions` | `5/2` real `2.5` con promoción de operandos | Resultado/anotación entera `2` | `_arithmetic_result_type` define explícitamente `int / int -> int`. La prueba pide una semántica diferente a la regla adoptada. No se alteró porque cambiarla afectaría semántica y código; requiere decisión del curso antes de tocar el analizador. | El promedio fuerza cálculo real; temperatura usa un entero `sonidos` y produce el resultado de la fórmula probada. | Podría cambiar programas nuevos con división int/int; los cinco casos probados no fallan. |
| `test_persona2.py` — `test_prefix_and_postfix_updates_preserve_form_and_value` | Valores anotados de prefijo/postfijo conforme a la forma del operador | Ambos nodos anotan el valor posterior al incremento; el estado final queda en 3 | El analizador define los operadores de actualización como expresiones con valor posterior. La prueba espera la semántica habitual de postfijo (valor previo). Discrepancia real de semántica del lenguaje frente a expectativa; no se modifica sin acordar la especificación. | Ninguno; Grupo 2 no usa `++` ni `--`. | El generador ejecuta el efecto de actualización; la discrepancia principal está en el valor de la expresión anotada. |
| `test_persona2.py` — `test_multiline_prefix_and_postfix_updates_preserve_form` | Anotaciones esperadas `[1, 3, 2, 2]` | `[2, 2, 2, 2]`; estado final de símbolos correcto `[2, 2, 2, 2]` | Misma regla de valor posterior para prefijo y postfijo. Prueba y regla actual discrepan respecto del valor de expresión; estado final coincide. | Ninguno; no se usan incrementos. | No cambia el efecto de las instrucciones generadas, aunque una expresión que consuma el resultado de `x++` requeriría especificación semántica clara. |
| `test_semantic_integration.py` — `test_valid_conversion_and_constant_value_reach_the_views` | Resumen semántico contiene conversión `int -> real` y valor constante | Resumen presenta “Análisis semántico correcto”; anotaciones y datos están en vistas AST/tabla | La prueba espera que el resumen agregue datos mostrados en otros paneles. La interfaz los distribuye entre árbol anotado y tabla; expectativa de presentación desactualizada. | Ninguno en compilación o salidas. | Ninguno. |
| `test_semantic_integration.py` — `test_valid_program_displays_real_semantic_results` | Resumen semántico contiene “PROGRAMA” | Resumen conciso; el árbol se presenta en la vista AST separada | La prueba confunde resumen de estado con el panel del árbol. Desactualizada respecto del diseño actual de vistas. | Ninguno. | Ninguno. |

Las dos discrepancias de incrementos y la de división son decisiones semánticas, no fallas que deban esconderse. Se deja su resolución para una especificación del lenguaje acordada; no corresponden a los cinco programas probados. El parser tampoco se amplió porque el requisito aquí es conservar la gramática funcional existente.

## 2. Recompilación independiente de los cinco ejercicios

`IDE/audit_grupo2.py` vuelve a leer cada `.txt` fuente, recorre lexer, parser, análisis semántico y AST validado, consulta/serializa la tabla de símbolos, genera `.tm` y `.ci`, guarda ambos y ejecuta desde disco el `.tm`. Los datos son alternativos a los de la prueba de referencia.

| Ejercicio | Entrada usada | Salidas observadas (y esperadas) | TM emitido / ejecutado | Resultado |
| --- | --- | --- | ---: | --- |
| Promedio | `24680 10 8.5 9.5 7 5` | matrícula `24680`; promedio `8` | 47 / 47 | PASS |
| Temperatura | `90` | `62.5` °F | 42 emitidas / 34 ejecutadas | PASS |
| Impuestos | `501` | impuesto `236.5`; total `737.5` | 93 / 42 | PASS |
| Llamadas | `3 1 2 2 4 3 9` | `7.59`, `1.68`, `0`; total `9.27` | 148 / 205 | PASS |
| Vinos | `2 2025 10 20 0 4 6 2026 15 30 8 5 7` | anuales `40`,`65`; tipo 2 máximo `2025`, `20`; totales por tipo `25`,`50`,`8`,`9`,`13`; año sin tipo 3 `2026` | 142 / 241 | PASS |

Evidencia reproducible por ejercicio: `IDE/outputs/auditoria_grupo2/ejercicio_0X_*.{source.txt,symbols.json,in,tm,ci,result.txt}` y `IDE/outputs/auditoria_grupo2/RESUMEN.md`. La prueba de referencia preexistente usa otros datos y queda conservada bajo `IDE/samples/grupo2/`.

Para el ejercicio 2 también se probaron `80→60`, `100→65`, `90→62.5`, `0→40` y `−5→−1`. El archivo TM incluye saltos condicionales `JGE`/`JEQ`; su CI incluye `ifFalse` y una etiqueta de salto. El centinela `−1` es el mecanismo de entrada inválida que admite el lenguaje, cuyo `cout` soporta valores numéricos pero no cadenas.

### Estructuras solicitadas por la docente

| Ejercicio | Requisito de clase | Estructura efectiva | Dictamen |
| --- | --- | --- | --- |
| 1 | Secuencial | Lecturas, suma/promedio, impresión | Cumplido |
| 2 | Selectivo | `if/else`: acepta `N >= 0`, calcula `N/4+40`; si no, imprime `-1` | Cumplido: condición de validación explícita y ramas reales en CI y TM. |
| 3 | Selectivo | `if/else` anidados para los tramos $20/$40 y umbral >$500 | Cumplido |
| 4 | Repetitivo | `while` sobre llamadas y selección por tipo/duración | Cumplido |
| 5 | Repetitivo | `while` sobre años más selección del máximo y vino tipo 3 en cero | Cumplido |

La condición aplicada valida el dominio físico de la entrada (conteo de sonidos no negativo), y además satisface la estructura selectiva indicada por la docente.

## 3. Compatibilidad con la TM de referencia

El `TM.EXE` dentro del ZIP original es un ejecutable DOS de 16 bits que Windows actual no inicia (WinError 216). El ZIP original no se alteró. Se extrajo `TM.C` a `tmp/audit/reference/` y se compiló localmente con GCC para ejecutar los mismos `.tm`; los cinco fueron aceptados y terminaron sin error. No se cambió el simulador de referencia.

| Aspecto | Hallazgo |
| --- | --- |
| Instrucciones | Solo `HALT`, `IN`, `OUT`, `ADD`, `SUB`, `MUL`, `DIV`, `LD`, `ST`, `LDA`, `LDC`, `JLT`, `JLE`, `JGT`, `JGE`, `JEQ`, `JNE`. Coinciden con la TM Louden. No hay opcode adicional. |
| Registros | Convención estándar: AC=0, AC1=1, GP=5, MP=6, PC=7. |
| Memoria | Las variables usan direcciones de la tabla de símbolos y base GP; temporales relativos a MP. Las direcciones generadas se mantienen dentro de límites probados. La TM C tiene memoria finita; entradas/programas muy grandes pueden agotarla. |
| Saltos | Desplazamiento relativo calculado como `destino - (emisión + 1)`, consistente con PC después de fetch. Saltos condicionales comparan AC con cero; comprobados en `if` y `while`. |
| Aritmética real | Escala 1000: entero→real multiplica por 1000; real→entero trunca al descartar la fracción según la operación/cast del lenguaje. Suma/resta mantienen escala; multiplicación divide el producto por 1000; división multiplica el numerador por 1000 antes de dividir. |
| Precisión | Tres cifras decimales como máximo. El simulador integrado imprime decimales legibles. La pérdida por truncamiento puede acumularse. No hay precisión arbitraria ni redondeo garantizado al final de cada operación. |
| Entrada/salida C | `IN`/`OUT` conservan instrucciones estándares. Comentarios anotan el tipo real, pero el C original los ignora. Para `real`, introducir el entero escalado por 1000 en el C y dividir su salida entre 1000; por ejemplo, 8.5 se introduce como 8500 y una salida cruda 737500 representa 737.5. Los enteros se ingresan directamente. |
| Desbordamiento | El runner Python usa enteros de precisión arbitraria, pero la TM C compila con `int` de 32 bits en esta máquina; multiplicaciones/desplazamientos grandes pueden desbordar o cambiar signo en el simulador C. Los cinco casos probados quedan en rango. No se agregó protección de overflow al generador. |

Salidas crudas del `TM.C` compilado, a escala donde corresponde: promedio `24680, 8000`; temperatura `60000`, `65000`, `62500`, `40000`, `−1` para entradas `80`, `100`, `90`, `0`, `−5`; impuestos `236500,737500`; llamadas `7590,1680,0,9270`; vinos `40000,2025,65000,25000,50000,8000,9000,13000,2026,30000`. El simulador integrado muestra las mismas cantidades reales en decimal (`8`, `50`, `236.5`, etc.). Los cinco `.tm` contienen únicamente instrucciones estándar; la parte decimal legible del simulador integrado depende de comentarios de tipo `IN/OUT`, ignorados por el C original.

Conclusión: se cumple la compatibilidad de sintaxis y ejecución requerida por el PDF con la máquina estándar; el formato estándar no ofrece por sí mismo formato de I/O decimal. La visualización decimal completa es una extensión del simulador integrado a través de comentarios, no una instrucción TM nueva.

## 4. GUI real

Se abrió `IDE/main.py` en la ventana Tkinter del proyecto y se cargaron sucesivamente los cinco fuentes originales desde el diálogo nativo de Windows. Los cinco se ejecutaron desde la GUI con entradas alternativas, regenerando y ejecutando el TM para cada fuente. Se observaron sus salidas indicadas arriba. Los botones de cada análisis y las vistas AST/árbol semántico, tabla, CI y TM se inspeccionaron de forma directa con el primer y el quinto fuente; el pipeline de ejecución compiló los cinco. La compilación sucesiva reemplazó el programa visible sin guardar archivos fuente.

El diálogo informa el número de instrucciones `IN` estáticas (3 para llamadas, 7 para vinos), aunque los ciclos requieren más valores; se verificó que acepta una lista más larga separada por comas y consume las 7 y 13 entradas completas. Si en la revisión falla una captura por formato, separar los valores con comas. El ejercicio de llamadas con solo los 3 valores que indica el mensaje falla correctamente por falta de datos, y el panel muestra `Faltan datos de entrada para la instrucción 20`.

Visualmente se comprobaron: carga de fuentes, editor y numeración de líneas, análisis léxico, sintáctico y semántico, árbol sintáctico (ventana emergente), árbol/AST semántico (ventana emergente y anotaciones), tabla de símbolos, código intermedio, instrucciones TM, ejecución, ingreso de entradas y resultados, y compilación sucesiva. Después de cargar otro fuente, los paneles muestran el último resultado hasta que se vuelve a pulsar su acción; el orden recomendado es cargar, pulsar los análisis y luego abrir cada pestaña. El panel de ejecución mostró mensajes de error cuando la entrada fue insuficiente. Se alternó la paleta de oscuro a claro y se confirmó visualmente el cambio; se dejó el IDE en tema claro al terminar. No se capturaron imágenes a disco.

**Cierre visual:** en esta sesión se introdujo `@` en el editor y el panel léxico mostró los diagnósticos de carácter no cerrado/símbolo no reconocido. En una sesión anterior se había observado la falla de ejecución por datos insuficientes. La automatización no permitió completar el caso semántico, los cinco valores de temperatura ni el rechazo visual de TM obsoleto. Las pruebas automatizadas sí cubren los tres errores de compilación, error por división entre cero y la invalidación de `.tm`/`.ci` tras cambios de fuente o compilación fallida. Estos casos visuales quedan pendientes para una demostración manual reproducible.

## 5. Inventario y revisión del delta

| Categoría | Archivos representativos | Uso |
| --- | --- | --- |
| Código funcional | `IDE/core/code_emitter.py`, `code_generator.py`, `intermediate_code.py`, `tm_runner.py`; cambios en `IDE/ui/ide_window.py`, `panels.py` | Generación y ejecución TM y vistas separadas CI/TM. |
| Pruebas | `IDE/test_tm_backend.py` y `IDE/test_persona1.py`, `test_persona2.py`, `test_semantic_integration.py` ya existentes | Backend, regresión y contratos anteriores. No se debilitaron expectativas. |
| Ejemplos | `IDE/samples/grupo2/ejercicio_0X_*.txt` | Cinco programas fuente y datos de prueba. |
| Artefactos reproducibles | `.tm`, `.ci`, `.in`, `.expected.txt`, `.result.txt`, `.status.txt` bajo `IDE/samples/grupo2/` y auditoría bajo `IDE/outputs/auditoria_grupo2/` | Código generado, entradas y salidas comparables. |
| Auditoría/automatización | `IDE/audit_grupo2.py`, `IDE/build_grupo2_examples.py` | Recompila y reconstruye ejemplos desde fuente. |
| Documentación | `AUDITORIA_FASE2.md`, `GUIA_DEMOSTRACION_GRUPO2.md`, informes de fase y `IDE/outputs/auditoria_grupo2/CIERRE_GUI.md` | Hallazgos, trazabilidad y evidencia observada. |
| Generados automáticos | `__pycache__` / `.pyc` tocados durante las pruebas | Ruido de ejecución; no son parte de la solución lógica y deben excluirse del envío. |
| Recursos/backups | `recursos/tiny-master (1) (1).zip`, `IDE/outputs/backups/ide_window.py.pre-backend.bak` | Preservados sin modificación ni eliminación. |

No se añadieron dependencias: `requirements.txt` permanece vacío. No se reconstruyeron componentes. Las salidas auxiliares de prueba ayudan a reproducir la auditoría; el proyecto no copia ni modifica el simulador original. La cifra aproximada de líneas incluye artefactos y documentación, no equivale a código ejecutable; la tabla anterior permite distinguirlos.

## 6. Matriz contra el PDF de entrega

| Requisito indicado en el documento | Estado | Evidencia |
| --- | --- | --- |
| Generar TM correcto desde árbol semántico válido | Cumplido y comprobado | Los cinco fuentes se recompilaron en `IDE/audit_grupo2.py`; cinco archivos `.tm` nuevos ejecutados desde disco. |
| Consultar tabla de símbolos para direcciones | Cumplido y comprobado | `*.symbols.json` de auditoría y columna dirección en pestaña Símbolos. |
| Traducir nodos del AST a instrucciones TM | Cumplido y comprobado | `.tm` guardados y ejecutados; `IN/OUT`, asignación, decisiones y ciclos de ejemplos. |
| Emitir `.ci` de tres direcciones y TM como productos paralelos | Cumplido y comprobado | Ambos se regeneraron para cada fuente; pestañas independientes. El simulador no toma `.ci`. |
| Usar registros y saltos relativos estándar de Louden | Cumplido y comprobado | Convención AC0/AC1/GP5/MP6/PC7; fórmula relativa; ejecución con `TM.C`. |
| Interfaz distingue claramente intermedio y código TM | Cumplido y comprobado | Pestañas “Intermedio” y “Código TM” inspeccionadas en GUI. |
| Ejecutar el `.tm` generado y mostrar entrada/salida | Cumplido y comprobado | Los cinco casos GUI terminaron con salidas; se verificó desde archivo recién generado. |
| Preparar ejemplos del Grupo 2 entregados | Cumplido y comprobado | Cinco fuentes de `IDE/samples/grupo2` y matriz independiente de auditoría. |
| Criterio de calificación: cada ejercicio se evalúa por separado en generación TM (1 punto) y ejecución (1 punto); la práctica vale 25% | Cumplido y comprobado en cuanto a evidencia técnica | La matriz siguiente separa generación/ejecución para los cinco ejercicios; la ponderación la determina el curso. |
| Generación TM ejercicio 1 | Cumplido y comprobado | 47 instrucciones; `.tm` de auditoría y pestaña Código TM. |
| Ejecución TM ejercicio 1 | Cumplido y comprobado | GUI 47 instrucciones, salidas `24680`, `8`. |
| Generación TM ejercicio 2 | Cumplido y comprobado | 42 instrucciones; incluye saltos `JGE`/`JEQ`; `.tm` de auditoría. |
| Ejecución TM ejercicio 2 | Cumplido y comprobado en runner y TM C | Entradas `80,100,90,0,−5`; salidas integradas `60,65,62.5,40,−1`. GUI visual pendiente. |
| Demostrar estructura selectiva del ejercicio 2, según la instrucción general | Cumplido | `if/else` valida conteo no negativo y genera saltos condicionales reales. |
| Generación TM ejercicio 3 | Cumplido y comprobado | 93 instrucciones; `.tm` de auditoría. |
| Ejecución TM ejercicio 3 | Cumplido y comprobado | GUI 42 pasos, impuesto `236.5` y total `737.5` para `$501`. |
| Generación TM ejercicio 4 | Cumplido y comprobado | 148 instrucciones; `.tm` de auditoría. |
| Ejecución TM ejercicio 4 | Cumplido y comprobado | GUI 205 pasos; cuatro llamadas y total `9.27`. |
| Generación TM ejercicio 5 | Cumplido y comprobado | 142 instrucciones; `.tm` de auditoría. |
| Ejecución TM ejercicio 5 | Cumplido y comprobado | GUI 241 pasos; diez salidas incluyendo máximo tipo 2 y año sin tipo 3. |
| Demostración decimal también en ejecutable DOS del ZIP | Parcialmente cumplido | Sintaxis TM válida; `TM.EXE` es DOS de 16 bits y no corre en Windows actual. Se compiló `TM.C`; este muestra escala cruda. El simulador integrado sí muestra decimal. |
| Revisión presencial en el entorno actual | Implementado, pero pendiente de comprobación | Los cinco flujos se comprobaron en GUI, pero la evaluación presencial futura queda pendiente por definición. |
| Entorno listo para revisar programas inesperados el día de la evaluación | Implementado, pero pendiente de comprobación | El backend se probó con 34 programas generales y casos de límite; no se puede validar un programa que todavía no se conoce. |
| Subir archivos después de revisión docente | No cumplido / no aplicable antes de esa revisión | No se ha hecho push ni merge; rama `compiladorfinal` se conserva. |

## Preparación académica

Los cinco programas generan y ejecutan. El ejercicio 2 ya satisface la estructura selectiva y los casos requeridos pasan. En la defensa, explicar el punto fijo si se usa el `TM.EXE` original; el C presenta valores reales escalados por 1000. Las seis fallas y un error del análisis semántico siguen siendo expectativas preexistentes; las discrepancias de división `int/int` y postfijo podrían influir en programas que los utilicen, aunque no afectan los cinco ejercicios. La evidencia visual del error semántico y del TM obsoleto queda pendiente; la invalidación se verifica en pruebas automatizadas.
