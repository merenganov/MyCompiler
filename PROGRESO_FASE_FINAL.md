# Progreso de la fase final

Actualizado: 6 de diciembre de 2026. Rama local: `compiladorfinal`.

## Completado

- Se preservó el estado de partida y el ZIP de referencia preexistente `recursos/tiny-master (1) (1).zip`.
- Se implementaron el emisor TM, generador general TM, generador CI de tres direcciones y simulador integrado en `IDE/core/`. La interfaz permite inspeccionar “Intermedio” y “Código TM” por separado y ejecutar el `.tm` generado a partir del texto actual.
- Se añadieron los cinco programas de Grupo 2, entradas y resultados de referencia, pruebas de backend y scripts para regenerar artefactos.
- Se hizo segunda compilación independiente desde cada fuente, recorriendo lexer, parser, análisis semántico, AST, tabla de símbolos, generación `.tm`/`.ci` y ejecución de los `.tm` guardados. Los cinco casos pasaron con datos alternativos; ver `IDE/outputs/auditoria_grupo2/RESUMEN.md`.
- Se probó la GUI Tkinter real. Los cinco programas se cargaron desde el selector y se ejecutaron sucesivamente con entradas alternativas. Los botones y paneles de análisis se inspeccionaron directamente con los ejercicios 1 y 5; en los cinco el botón de ejecución recompiló el fuente actual y ejecutó su TM.
- Se corrigió `anioMaximo` de real a entero en el fuente de vinos, ya que almacena un año. La salida del simulador C de referencia pasó de año escalado a `2026`.
- Se compiló el fuente `TM.C` del ZIP con GCC y se ejecutaron los cinco `.tm`; los archivos usan instrucciones estándar. El ejecutable DOS original no inicia en Windows actual (WinError 216).
- `python -m py_compile ...`: aprobado.
- `python -m unittest test_tm_backend -v`: 13 pruebas aprobadas.
- `python build_grupo2_examples.py`: cinco programas aprobados desde sus `.tm` guardados.
- `python test_persona1.py`: finalizó con código 0.

## Regresión previa

`python -m unittest test_persona2 test_semantic_integration -v`: 103 pruebas, 6 fallas y 1 error preexistentes. Cada prueba, su resultado esperado/obtenido, causa raíz y posible impacto se documentan en `AUDITORIA_FASE2.md`. No se cambiaron expectativas ni se deshabilitaron pruebas. No se modificaron el parser ni el analizador semántico porque tres discrepancias requieren acordar primero la gramática/semántica del lenguaje.

`python -m unittest discover -s IDE -p 'test*.py' -v` no se considera terminado: `test_persona3.py` abre su propio mainloop de Tkinter y queda interactivo.

## Limitaciones y asuntos para presentar

- La regla general de clase etiqueta 2 y 3 como selectivos; el problema 2 solo da una fórmula matemática. Se implementó literalmente y se reporta el requisito estructural como parcial, sin inventar una condición.
- El punto fijo usa escala 1000 y precisión de hasta tres decimales. El simulador integrado interpreta anotaciones en comentarios para mostrar decimales; el `TM.C` original los ignora y muestra enteros escalados. El `.tm` contiene solo instrucciones estándares.
- El diálogo de ejecución cuenta instrucciones de entrada `IN` estáticas. Para los ejercicios repetitivos 4 y 5 se probó que acepta listas más largas separadas por comas y consume todos los valores durante los ciclos.
- En la GUI se observaron las paletas oscura y clara y los números de línea. Se probó el error de ejecución por datos insuficientes. No se provocó un error de análisis visual; los pasos manuales están indicados en el informe de auditoría. La ventana quedó en tema claro.

## Estado del repositorio

No se hizo push ni merge. La rama `compiladorfinal`, los recursos originales y el respaldo previo de `ide_window.py` permanecen. La guía presencial está en `GUIA_DEMOSTRACION_GRUPO2.md`.
