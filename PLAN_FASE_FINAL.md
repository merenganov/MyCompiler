# Plan de la fase final

Fecha de diagnóstico: 5 de diciembre de 2026. Rama de trabajo: `compiladorfinal`.

## Objetivo

Conectar el AST validado semánticamente y la tabla de símbolos con dos salidas paralelas: instrucciones `.tm` y código intermedio de tres direcciones `.ci`. Ejecutar las instrucciones desde el archivo `.tm` y hacer visibles ambas salidas en el IDE.

## Correspondencia entre AST y generador

| AST de este proyecto | Uso en la generación |
| --- | --- |
| `PROGRAMA`, `MAIN`, `BLOQUE`, `THEN`, `ELSE`, `CUERPO` | Recorrido en orden de las sentencias hijas. |
| `DECLARAR` | Reserva de símbolos; las inicializaciones se traducen como asignaciones. |
| `OPERADOR` con `ASSIGN` | Evalúa el segundo hijo y guarda el valor en la dirección anotada en el identificador del primer hijo. |
| `NUMERO`, `IDENTIFICADOR` | Constantes numéricas o cargas de la memoria de datos. |
| `OPERADOR` aritmético, relacional o lógico | Evalúa operandos y emite operaciones y saltos TM. |
| `IF` con `CONDICION`, `THEN` y opcional `ELSE` | Emite salto condicional y salto de salida parcheados. |
| `WHILE` con `CONDICION` y cuerpo | Emite prueba, salto de salida y salto relativo al inicio. |
| `DO_WHILE`, `DO_UNTIL` con `CUERPO` y `CONDICION` | Ejecuta primero el cuerpo y después prueba si repetir. |
| `CIN`, `COUT` | Emite `IN`/`OUT` y usa los identificadores/expressiones validados. |

El parser produce nodos `SyntaxNode` con `name`, `token`, `children` y anotaciones. El análisis semántico clona el AST, anota `type`, `scope`, `address`, `semantic_status` y otras propiedades, y entrega el `SymbolTable` en `SemanticResult`. El generador usa ese AST anotado y las direcciones que la tabla asignó; no reinterpreta el código fuente.

## Componentes

- `IDE/core/code_emitter.py`: formato textual TM, direcciones de instrucción, comentarios, reserva y parcheo de saltos relativos a PC.
- `IDE/core/code_generator.py`: recorrido general del AST validado, expresiones, controles, entrada/salida y acceso a símbolos.
- `IDE/core/intermediate_code.py`: salida independiente `.ci` con temporales y etiquetas.
- `IDE/core/tm_runner.py`: simulador del formato Louden TM; carga el texto del `.tm` ya generado, no ejecuta el AST ni el `.ci`.
- `IDE/ui/ide_window.py` y `IDE/ui/panels.py`: compilación nueva desde el texto actual, persistencia de `.tm` y `.ci`, vistas separadas y ejecución del archivo `.tm` actual.
- `IDE/build_grupo2_examples.py`: recompila los cinco ejemplos y registra resultados reproducibles.

## Convenciones de la TM

Se usan `AC=0`, `AC1=1`, `GP=5`, `MP=6` y `PC=7`. Las variables consultan las direcciones únicas de la tabla de símbolos, relativas a `GP`; las direcciones permanecen distintas aunque dos variables tengan el mismo nombre en ámbitos distintos. Los temporales se guardan con desplazamientos negativos respecto de `MP`, inicializado desde la celda superior de la memoria de datos. Los saltos se convierten a desplazamientos relativos con `destino - (instrucción + 1)`.

La máquina de referencia del ZIP emplea memoria entera. Para mantener instrucciones TM enteras y admitir reales, el generador representa los reales con punto fijo de escala 1000. El simulador del proyecto interpreta los comentarios `INPUT_TYPE real` y `OUTPUT_TYPE real` para convertir entrada y presentar salida decimal. La precisión de reales es de tres decimales y la aritmética usa celdas enteras; entradas muy grandes pueden exceder la capacidad de la TM C original.

## Alcance y límites conocidos

- Las cinco soluciones se expresan con declaraciones, asignaciones, condiciones, ciclos, `cin` y `cout`; el ejercicio de vinos usa variables escalares porque el lenguaje actual no ofrece arreglos.
- No se incorporan arreglos, cadenas de salida, ni llamadas a funciones ejecutables: el análisis semántico actual no valida firmas de función y esas construcciones no se traducen a TM.
- La división por cero en expresiones constantes se detiene durante el análisis semántico; la división por cero dependiente de entrada se informa en tiempo de ejecución.
- Los literales booleanos sirven como operandos de control; la salida TM conserva el formato numérico `0`/`1`.

## Validación planeada

1. Registrar estado Git, rama, archivos no rastreados y estado base de las pruebas.
2. Añadir backend y conectar el IDE sin sustituir las fases léxica, sintáctica ni semántica.
3. Probar expresiones, controles, ámbitos, punto fijo, errores y salidas `.ci`/`.tm`.
4. Compilar y ejecutar los cinco ejemplos y guardar sus datos, resultados esperados y obtenidos.
5. Iniciar el IDE real y registrar qué partes de la validación gráfica se comprobaron.
6. Dejar explícitas las limitaciones que no se pudieron verificar en esta sesión.
