# Progreso de la fase final

Actualizado: 6 de diciembre de 2026. Rama local: `compiladorfinal`.

## Completado

- Se preservó el estado de partida y el ZIP de referencia preexistente `recursos/tiny-master (1) (1).zip`.
- Se implementaron el emisor TM, generador general TM, generador CI de tres direcciones y simulador integrado en `IDE/core/`. La interfaz permite inspeccionar “Intermedio” y “Código TM” por separado y ejecutar el `.tm` generado a partir del texto actual.
- Se añadieron los cinco programas de Grupo 2, entradas y resultados de referencia, pruebas de backend y scripts para regenerar artefactos.
- Se hizo segunda compilación independiente desde cada fuente, recorriendo lexer, parser, análisis semántico, AST, tabla de símbolos, generación `.tm`/`.ci` y ejecución de los `.tm` guardados. Los cinco casos pasaron con datos alternativos; ver `IDE/outputs/auditoria_grupo2/RESUMEN.md`.
- Se probó la GUI Tkinter real con los cinco programas en la ronda anterior. En este cierre se observó desde la GUI un error léxico al introducir `@`; el automatizador no permitió completar desde pantalla los demás errores ni los casos de temperatura. La invalidación por cambios de fuente y compilación incorrecta sí está cubierta por la prueba del backend.
- Se corrigió `anioMaximo` de real a entero en el fuente de vinos, ya que almacena un año. La salida del simulador C de referencia pasó de año escalado a `2026`.
- Se compiló el fuente `TM.C` del ZIP con GCC y se ejecutaron los cinco `.tm`; los archivos usan instrucciones estándar. El ejecutable DOS original no inicia en Windows actual (WinError 216).
- `python -m py_compile ...`: aprobado.
- `python -m unittest test_tm_backend -v`: 14 pruebas aprobadas, incluida la selección del ejercicio 2 y sus cinco entradas requeridas.
- `python build_grupo2_examples.py`: cinco programas aprobados desde sus `.tm` guardados.
- `python test_persona1.py`: finalizó con código 0.

## Regresión previa

`python -m unittest test_persona2 test_semantic_integration -v`: 103 pruebas, 6 fallas y 1 error preexistentes. Cada prueba, su resultado esperado/obtenido, causa raíz y posible impacto se documentan en `AUDITORIA_FASE2.md`. No se cambiaron expectativas ni se deshabilitaron pruebas. No se modificaron el parser ni el analizador semántico porque tres discrepancias requieren acordar primero la gramática/semántica del lenguaje.

`python -m unittest discover -s IDE -p 'test*.py' -v` no se considera terminado: `test_persona3.py` abre su propio mainloop de Tkinter y queda interactivo.

## Limitaciones y asuntos para presentar

- El ejercicio 2 ahora valida `sonidos >= 0` con `if/else`, calcula la fórmula en la rama válida y emite `-1` como centinela numérico en la rama inválida. El TM contiene saltos condicionales reales.
- El punto fijo usa escala 1000 y precisión de hasta tres decimales. El simulador integrado interpreta anotaciones en comentarios para mostrar decimales; el `TM.C` original los ignora y muestra enteros escalados. El `.tm` contiene solo instrucciones estándares.
- El diálogo de ejecución cuenta instrucciones de entrada `IN` estáticas. Para los ejercicios repetitivos 4 y 5 se probó que acepta listas más largas separadas por comas y consume todos los valores durante los ciclos.
- La GUI muestra un error léxico provocado en el cierre y ya se había comprobado una falla de ejecución por datos insuficientes. Queda pendiente la evidencia visual de error semántico y los casos de temperatura y el rechazo de TM obsoleto; los tests automatizados cubren invalidación ante fuente válida modificada y ante compilaciones léxica, sintáctica y semánticamente incorrectas.

## Estado del repositorio

No se hizo push ni merge. La rama `compiladorfinal`, los recursos originales y el respaldo previo de `ide_window.py` permanecen. La guía presencial está en `GUIA_DEMOSTRACION_GRUPO2.md`.
