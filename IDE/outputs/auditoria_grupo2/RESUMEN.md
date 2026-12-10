# Recompilación independiente de Grupo 2

Cada caso vuelve a leer el `.txt` fuente, ejecuta lexer, parser, analizador semántico y generadores; luego guarda `.tm`/`.ci` y ejecuta desde disco el `.tm` recién emitido.

## ejercicio_01_promedio

- Fuente recompilada: `IDE/samples/grupo2/ejercicio_01_promedio.txt`.
- Léxico: PASS; sintaxis: PASS; semántica: PASS; AST validado: PASS.
- Tabla de símbolos serializada: `ejercicio_01_promedio.symbols.json` (7 símbolos).
- Código TM: PASS (47 instrucciones emitidas). Código intermedio `.ci`: PASS.
- Datos alternativos: `24680 10 8.5 9.5 7 5`.
- Salida esperada/obtenida: `24680 / 8`.
- Ejecución del archivo guardado `.tm`: PASS (47 pasos).

## ejercicio_02_temperatura

- Fuente recompilada: `IDE/samples/grupo2/ejercicio_02_temperatura.txt`.
- Léxico: PASS; sintaxis: PASS; semántica: PASS; AST validado: PASS.
- Tabla de símbolos serializada: `ejercicio_02_temperatura.symbols.json` (2 símbolos).
- Código TM: PASS (42 instrucciones emitidas). Código intermedio `.ci`: PASS.
- Datos alternativos: `90`.
- Salida esperada/obtenida: `62.5`.
- Ejecución del archivo guardado `.tm`: PASS (34 pasos).

## ejercicio_03_impuestos

- Fuente recompilada: `IDE/samples/grupo2/ejercicio_03_impuestos.txt`.
- Léxico: PASS; sintaxis: PASS; semántica: PASS; AST validado: PASS.
- Tabla de símbolos serializada: `ejercicio_03_impuestos.symbols.json` (3 símbolos).
- Código TM: PASS (93 instrucciones emitidas). Código intermedio `.ci`: PASS.
- Datos alternativos: `501`.
- Salida esperada/obtenida: `236.5 / 737.5`.
- Ejecución del archivo guardado `.tm`: PASS (42 pasos).

## ejercicio_04_llamadas

- Fuente recompilada: `IDE/samples/grupo2/ejercicio_04_llamadas.txt`.
- Léxico: PASS; sintaxis: PASS; semántica: PASS; AST validado: PASS.
- Tabla de símbolos serializada: `ejercicio_04_llamadas.symbols.json` (7 símbolos).
- Código TM: PASS (148 instrucciones emitidas). Código intermedio `.ci`: PASS.
- Datos alternativos: `3 1 2 2 4 3 9`.
- Salida esperada/obtenida: `7.59 / 1.68 / 0 / 9.27`.
- Ejecución del archivo guardado `.tm`: PASS (205 pasos).

## ejercicio_05_vinos

- Fuente recompilada: `IDE/samples/grupo2/ejercicio_05_vinos.txt`.
- Léxico: PASS; sintaxis: PASS; semántica: PASS; AST validado: PASS.
- Tabla de símbolos serializada: `ejercicio_05_vinos.symbols.json` (16 símbolos).
- Código TM: PASS (142 instrucciones emitidas). Código intermedio `.ci`: PASS.
- Datos alternativos: `2 2025 10 20 0 4 6 2026 15 30 8 5 7`.
- Salida esperada/obtenida: `40 / 2025 / 65 / 25 / 50 / 8 / 9 / 13 / 2026 / 30`.
- Ejecución del archivo guardado `.tm`: PASS (241 pasos).

