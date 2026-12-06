# Guía de demostración presencial — Grupo 2

## Antes de iniciar

Abra PowerShell y ejecute estos comandos:

```powershell
Set-Location 'C:\Users\heral\Documents\Culturauaapp\MyCompiler\IDE'
python main.py
```

Los fuentes originales están en `C:\Users\heral\Documents\Culturauaapp\MyCompiler\IDE\samples\grupo2\`.

En el IDE, use el botón de carpeta para abrir cada archivo. Si aparece “Cambios sin guardar”, seleccione **No**; el asterisco del título aparece por el comportamiento del editor aunque el fuente cargado no se haya alterado. Después de cargar un programa nuevo, pulse de nuevo los botones “Léxico”, “Sintáctico” y “Semántico” para actualizar sus vistas: los paneles conservan el último resultado hasta la nueva acción. Use el texto “Intermedio” para compilar/mostrar `.ci`, la pestaña **Código TM** para las instrucciones TM, la pestaña **Símbolos** para la tabla y el botón triangular de ejecución para compilar el texto actual, solicitar datos y correr el TM nuevo. El AST/árbol se abre desde el análisis semántico.

Los cinco códigos completos se incluyen a continuación para que pueda recuperarlos en caso de necesitar una carga manual en el editor. En la prueba de esta auditoría se abrieron los fuentes desde el diálogo, sin guardar modificaciones. Los nombres exactos son:

1. `ejercicio_01_promedio.txt`
2. `ejercicio_02_temperatura.txt`
3. `ejercicio_03_impuestos.txt`
4. `ejercicio_04_llamadas.txt`
5. `ejercicio_05_vinos.txt`

## Ejercicio 1 — Promedio (secuencial)

**Fuente:** `ejercicio_01_promedio.txt`.

```text
main {
    int matricula;
    real calificacion1, calificacion2, calificacion3, calificacion4, calificacion5;
    real promedio;

    cin(matricula);
    cin(calificacion1, calificacion2, calificacion3, calificacion4, calificacion5);
    promedio = (calificacion1 + calificacion2 + calificacion3 + calificacion4 + calificacion5) / 5;

    cout(matricula);
    cout(promedio);
}
```

**Qué hace:** recibe la matrícula y las cinco calificaciones, calcula la media aritmética e imprime matrícula y promedio.

**Datos para teclear:** `123456 80.5 90 100 70 89.5` (matrícula, calificación 1–5).

**Salidas esperadas:** `123456`, después `86`.

## Ejercicio 2 — Temperatura del grillo (fórmula directa)

**Fuente:** `ejercicio_02_temperatura.txt`.

```text
main {
    int sonidos;
    real temperatura;

    cin(sonidos);
    temperatura = sonidos / 4 + 40;
    cout(temperatura);
}
```

**Qué hace:** aplica `T = N/4 + 40` para transformar los sonidos por minuto en Fahrenheit.

**Datos para teclear:** `20`.

**Salida esperada:** `45` °F.

**Nota sobre estructura:** la instrucción general de clase etiqueta los ejercicios 2 y 3 como selectivos; el problema de temperatura solo define una fórmula y no propone una condición. La versión implementa exactamente la regla escrita, sin añadir una selección artificial. Si la docente pide una selección, explique que el enunciado no define una rama alternativa.

## Ejercicio 3 — Impuesto progresivo (selectivo)

**Fuente:** `ejercicio_03_impuestos.txt`.

```text
main {
    real precio, impuesto, total;

    cin(precio);
    impuesto = 0;

    if (precio > 500) {
        impuesto = 6 + (precio - 40) * 0.50;
    } else {
        if (precio > 40) {
            impuesto = 6 + (precio - 40) * 0.40;
        } else {
            if (precio > 20) {
                impuesto = (precio - 20) * 0.30;
            }
        }
    }

    total = precio + impuesto;
    cout(impuesto);
    cout(total);
}
```

**Qué hace:** no cobra impuesto en los primeros $20; los siguientes $20 van al 30%; después aplica 40%, o 50% al excedente si el precio es mayor que $500. Los $6 representan los $20 entre $20 y $40 gravados al 30%.

**Datos para teclear:** `600`.

**Salidas esperadas:** impuesto `286`; total `886`.

## Ejercicio 4 — Llamadas telefónicas (repetitivo y selectivo)

**Fuente:** `ejercicio_04_llamadas.txt`.

```text
main {
    int cantidad, numero, tipo, llamadasLocales;
    real duracion, costo, total;

    cin(cantidad);
    numero = 1;
    llamadasLocales = 0;
    total = 0;

    while (numero <= cantidad) {
        cin(tipo);
        cin(duracion);
        costo = 0;

        if (tipo == 1) {
            if (duracion <= 3) {
                costo = 7.59;
            } else {
                costo = 7.59 + (duracion - 3) * 3.03;
            }
        } else {
            if (tipo == 2) {
                if (duracion <= 3) {
                    costo = 1.20;
                } else {
                    costo = 1.20 + (duracion - 3) * 0.48;
                }
            } else {
                if (tipo == 3) {
                    llamadasLocales++;
                    if (llamadasLocales > 50) {
                        costo = 0.60;
                    }
                }
            }
        }

        total = total + costo;
        cout(costo);
        numero++;
    }

    cout(total);
}
```

**Qué hace:** recorre cada llamada. Tipo `1` es internacional, `2` nacional y `3` local. Internacional/nacional cobran una tarifa base de hasta 3 minutos y tarifa adicional por cada minuto extra. Solo las llamadas locales incrementan el contador de las 50 gratuitas; desde la local 51 cuestan $0.60. Imprime cada costo y al final el total.

**Datos para teclear, en orden:** `4 1 4 2 5 3 9 3 2`.

Significa cuatro llamadas: internacional de 4 min, nacional de 5 min, local de 9 min, local de 2 min.

**Salidas esperadas:** `10.62`, `2.16`, `0`, `0`, total `12.78`.

**Caso alternativo comprobado en la auditoría:** `3 1 2 2 4 3 9` da `7.59`, `1.68`, `0`, total `9.27`.

## Ejercicio 5 — Producción de vinos (repetitivo y selectivo)

**Fuente:** `ejercicio_05_vinos.txt`.

```text
main {
    int cantidadAnios, aniosProcesados, anio;
    real vino1, vino2, vino3, vino4, vino5;
    real total1, total2, total3, total4, total5, totalAnual;
    real maximoVino2;
    int anioMaximo;

    cin(cantidadAnios);
    aniosProcesados = 0;
    total1 = 0;
    total2 = 0;
    total3 = 0;
    total4 = 0;
    total5 = 0;
    maximoVino2 = -1;
    anioMaximo = 0;

    while (aniosProcesados < cantidadAnios) {
        cin(anio);
        cin(vino1, vino2, vino3, vino4, vino5);
        totalAnual = vino1 + vino2 + vino3 + vino4 + vino5;
        cout(totalAnual);

        total1 = total1 + vino1;
        total2 = total2 + vino2;
        total3 = total3 + vino3;
        total4 = total4 + vino4;
        total5 = total5 + vino5;

        if (vino2 > maximoVino2) {
            maximoVino2 = vino2;
            anioMaximo = anio;
        }
        if (vino3 == 0) {
            cout(anio);
        }

        aniosProcesados++;
    }

    cout(total1);
    cout(total2);
    cout(total3);
    cout(total4);
    cout(total5);
    cout(anioMaximo);
    cout(maximoVino2);
}
```

**Qué hace:** por cada año lee cinco producciones, imprime el total anual, acumula los litros de cada tipo, encuentra el año con mayor producción del tipo 2 e imprime cada año donde el tipo 3 fue cero. Al final imprime los cinco totales, el año máximo del tipo 2 y los litros máximos.

**Datos para teclear, en orden:** `3 2022 100 200 0 50 60 2023 150 350 20 70 80 2024 200 300 130 170 170`.

Son 3 años. Cada grupo tiene año y cantidades de vino 1 a 5.

**Salidas esperadas:** totales anuales `410`, `670`, `970`; año sin vino 3: `2022`; totales tipo 1–5: `450`, `850`, `150`, `290`, `310`; máximo tipo 2: año `2023`, cantidad `350`.

**Datos alternativos comprobados en la auditoría:** `2 2025 10 20 0 4 6 2026 15 30 8 5 7`. Sus salidas esperadas son: totales anuales `40`,`65`; año sin tipo 3 `2025`; totales tipo `25`,`50`,`8`,`9`,`13`; máximo tipo 2 `2026`, `30`.

## Pasos para explicar TM y CI

1. Abra el fuente y seleccione **Léxico**; explique que el lexer reconoce identificadores, números, palabras reservadas y signos.
2. Seleccione **Sintáctico**; se muestra el árbol que corresponde a la gramática.
3. Seleccione **Semántico**; revise el mensaje de estado, el AST anotado y **Símbolos**. Las direcciones de variables salen de la tabla.
4. Pulse **Intermedio** para generar/ver el `.ci`, representación de tres direcciones con temporales y etiquetas.
5. Pulse **Código TM** para mostrar las instrucciones de máquina (`LD`, `ST`, `ADD`, `JLE`, etc.). El TM se genera desde el AST y la tabla de símbolos.
6. Pulse el botón triangular. Escriba las entradas según el orden indicado y confirme. Revise el panel **Ejecución**.
7. Para ejercicios 4 y 5, escriba toda la lista separada por comas aunque el diálogo anuncie el número de entradas `cin` estáticas (3 y 7, respectivamente). Se verificó que la GUI consume los valores adicionales dentro del ciclo. Si escribe solo el número indicado en el mensaje, la ejecución se detendrá al pedir más entradas.

**Diferencia entre `.ci` y `.tm`:** `.ci` es una lista de operaciones de tres direcciones que facilita revisar la traducción. `.tm` son instrucciones ejecutables para la máquina Tiny. Se generan por separado del AST validado; el simulador ejecuta el archivo `.tm`, nunca el `.ci`.

**Punto fijo decimal:** la TM de referencia guarda enteros. El compilador codifica valores reales con escala 1000: `8.5` se representa como `8500`, `0.48` como `480`. En multiplicación se divide el producto entre 1000; para división se multiplica el numerador por 1000 antes de dividir. La salida del simulador integrado interpreta las anotaciones de I/O y muestra decimales con hasta tres cifras. La implementación C original ignora comentarios y presenta el entero escalado; para leer `737500`, divida entre 1000 para obtener `737.5`. Operaciones pueden truncar fracciones y el C original tiene rango entero finito.

## Preguntas posibles

**¿Qué produce el compilador?** Genera `.ci` y `.tm` en salidas separadas desde el AST semánticamente válido. El simulador carga y ejecuta `.tm`.

**¿Cómo se resuelven las variables?** La tabla de símbolos guarda tipo y dirección. El generador usa esas direcciones con el registro base GP.

**¿Cómo funcionan los saltos?** El destino se parchea usando desplazamiento relativo con `destino - (emisión + 1)`, como requiere la convención de PC de Tiny.

**¿Por qué no se ve el decimal en el TM C del ZIP?** La máquina original imprime celdas enteras y no lee los comentarios de tipo. Los TM generados siguen usando instrucciones estándar; el simulador integrado formatea el punto fijo a decimal.

**¿Por qué el promedio da 86 con calificaciones decimales?** El promedio de `80.5, 90, 100, 70, 89.5` es 86. La escala 1000 conserva precisión durante las operaciones y la salida integrada elimina ceros finales.

**¿Y el ejercicio 2 que debía ser selectivo?** La instrucción general lo etiqueta así, pero el enunciado de temperatura solo especifica una ecuación. El código implementa la fórmula exacta y evita una condición sin justificación.

**¿Qué limitaciones se conocen?** Tres decimales de precisión fija, operaciones con truncamiento, límites finitos de memoria/pasos y rango de `int` en la TM C. La división `int/int` y el valor de expresión `x++` tienen expectativas en pruebas antiguas que difieren de la regla semántica actual; no afectan estos cinco ejemplos.
