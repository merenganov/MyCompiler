# Resultados de pruebas

Fecha: 6 de diciembre de 2026. Python 3.13, rama `compiladorfinal`.

## Backend y fuentes

| Comprobación | Resultado |
| --- | --- |
| `python -m py_compile core\code_emitter.py core\code_generator.py core\intermediate_code.py core\tm_runner.py ui\ide_window.py test_tm_backend.py build_grupo2_examples.py audit_grupo2.py` | Aprobado |
| `python -m unittest test_tm_backend -v` | 14 pruebas aprobadas; agrega validación selectiva de temperatura y cinco valores de frontera |
| Matriz de programas generales | 34/34 resultados esperados |
| Impuestos a precios 10, 20, 30, 40, 500, 501 | 6/6 |
| Vinos: producción cero, máximo empatado y decimales | 3/3; en empate se conserva el primer año |
| Llamadas locales | Primeras 50 gratuitas; la local 51 cuesta $0.60 |
| `python build_grupo2_examples.py` | 5/5 `.tm` guardados ejecutados y aprobados |
| Análisis inválido, división por cero, saltos y memoria | Rechazo/error controlado según caso; direcciones y saltos aprobados |
| `python test_persona1.py` | Código de salida 0 |

## Recompilación independiente

`python IDE/audit_grupo2.py` vuelve a abrir cada fuente y genera una copia auditada bajo `IDE/outputs/auditoria_grupo2/`. Recorre lexer, parser, semántica, AST validado, tabla de símbolos, generación TM, generación CI y ejecución desde el `.tm` recién guardado.

| Programa | Entradas alternativas | Salidas y pasos del simulador integrado | TM emitido | Estado |
| --- | --- | --- | ---: | --- |
| Promedio | `24680 10 8.5 9.5 7 5` | `24680`, `8`; 47 pasos | 47 instrucciones | PASS |
| Temperatura | `90` | `62.5`; 34 pasos | 42 instrucciones | PASS |
| Impuestos | `501` | `236.5`, `737.5`; 42 pasos | 93 instrucciones | PASS |
| Llamadas | `3 1 2 2 4 3 9` | `7.59`, `1.68`, `0`, `9.27`; 205 pasos | 148 instrucciones | PASS |
| Vinos | `2 2025 10 20 0 4 6 2026 15 30 8 5 7` | `40`, `2025`, `65`, `25`, `50`, `8`, `9`, `13`, `2026`, `30`; 241 pasos | 142 instrucciones | PASS |

La evidencia por fase incluye `*.source.txt`, `*.symbols.json`, `*.in`, `*.tm`, `*.ci` y `*.result.txt`. La lista de entradas de llamadas contiene siete datos y vinos trece: excede el contador de `IN` estáticos que muestra el diálogo, pero la GUI y el runner consumen las entradas del ciclo correctamente.

## GUI

Se inició `IDE/main.py` y desde el diálogo nativo de Windows se cargaron sucesivamente los cinco `.txt`; cada botón de ejecución recompiló el fuente actual y produjo un TM nuevo. Se inspeccionaron directamente los botones y paneles de análisis, AST/árboles, Símbolos, Intermedio y Código TM con los ejercicios 1 y 5. Se ingresaron datos y se comprobaron resultados para los cinco: ejercicio 1 `24680, 8` en 47 instrucciones; 2 `50` en 25; 3 `236.5, 737.5` en 42; 4 `7.59, 1.68, 0, 9.27` en 205; 5 diez resultados esperados en 241. La secuencia de compilación sucesiva cambió entre programas sin guardar los fuentes.

También se observó que una entrada incompleta falla con `Faltan datos de entrada para la instrucción 20`. Se comprobó el cambio visual de tema oscuro a claro y se dejó el IDE en claro. Se observaron números de línea y paneles anteriores. Se provocó un error léxico (`@`) desde el editor y el panel mostró los diagnósticos del lexer. Ya se había observado en GUI el error de ejecución por datos insuficientes. La automatización de esta sesión no permitió completar en pantalla el caso semántico ni las cinco entradas de temperatura ni la comprobación de TM obsoleto; las pruebas automatizadas cubren el manejo de errores y la invalidación de archivos. Al cargar otro fuente, hay que pulsar su botón de análisis para refrescar cada panel.

## Simulador C de referencia

El `.EXE` de referencia es DOS de 16 bits y Windows actual lo rechaza (WinError 216). Se compiló una copia extraída de `TM.C` en `tmp/audit/reference/`; los cinco `.tm` se aceptaron y terminaron correctamente. Las salidas C, expresadas en valor crudo, fueron: promedio `24680, 8000`; temperatura `60000`, `65000`, `62500`, `40000`, `-1` para `80`, `100`, `90`, `0`, `-5`; impuestos `236500, 737500`; llamadas `7590,1680,0,9270`; vinos `40000,2025,65000,25000,50000,8000,9000,13000,2026,30000`. Los valores reales se escalan por 1000; el simulador integrado muestra decimales legibles. Los `.tm` contienen solo instrucciones Tiny estándar, sin opcodes propios.

## Pruebas semánticas/integración preexistentes

`python -m unittest test_persona1 test_persona2 test_semantic_integration test_tm_backend -v`: 117 pruebas, 6 fallas y 1 error. Las siete discrepancias coinciden con las fallas preexistentes documentadas en `AUDITORIA_FASE2.md`; las nuevas pruebas del ejercicio 2 y de invalidación de TM pasan. Incluyen el parser para `while` sin llaves, líneas de uso repetidas en símbolos, semántica de división `int/int`, anotaciones de prefijo/postfijo y dos expectativas del panel-resumen semántico. No se desactivaron ni alteraron pruebas. Se clasifican individualmente en `AUDITORIA_FASE2.md`; no afectan los cinco casos comprobados, aunque división y actualización pueden afectar programas distintos.

`python -m unittest discover -s IDE -p 'test*.py' -v` no concluyó como suite porque encuentra `test_persona3.py`, que abre una ventana Tkinter con `mainloop` interactivo.

## Límites numéricos

Escala real: 1000. Salidas legibles hasta tres decimales; algunas operaciones truncan el sobrante. El runner Python usa enteros grandes, mientras el C compilado usa `int` de 32 bits y puede desbordarse en casos grandes. No hay protección de overflow en el generador. Ver el análisis de instrucciones, conversiones y rango en `AUDITORIA_FASE2.md`.
