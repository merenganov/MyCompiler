# Evidencia GUI del cierre

Fecha: 6 de diciembre de 2026.

- Se inició `IDE/main.py` y se observó la ventana Tkinter y sus paneles.
- Se introdujeron símbolos inválidos en el editor y se pulsó **Léxico**. El panel inferior mostró diagnósticos léxicos de carácter no cerrado y símbolo no reconocido. La composición de llaves desde el automatizador de teclado también quedó afectada por el mapa de teclas; no se registra como fuente sintáctica válida.
- La falla de ejecución por datos de entrada insuficientes ya se había observado en GUI durante la auditoría anterior: `Faltan datos de entrada para la instrucción 20`.
- En esta sesión también se escribió `main` (léxico válido pero incompleto) y el panel sintáctico mostró el error “Se esperaba un bloque ... después de main”. No se logró provocar desde la pantalla un error semántico limpio, ejecutar los cinco valores de temperatura ni inspeccionar visualmente el bloqueo de TM obsoleto. No se afirma que estos casos se hayan probado en la GUI.
- Pruebas automatizadas complementarias: lexer/parser/semántica y división entre cero; recompilación y ejecución de una fuente modificada; invalidación de `.tm` y `.ci` ante fuentes léxica, sintáctica o semánticamente incorrectas.

No se guardaron capturas; los resultados GUI anteriores se describen en `AUDITORIA_FASE2.md`.
