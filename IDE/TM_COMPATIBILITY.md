# Compatibilidad de salida de texto con la TM original

El archivo `.tm` conserva exclusivamente el formato de instrucciones numéricas de Louden. No se agregó ningún opcode. Cada literal `CADENA` en `cout` se representa mediante comentarios que empiezan con `* OUTPUT_TEXT_B64` y una instrucción `LDA AC,0(AC)`, que es un no-op válido de la TM. Los comentarios se asocian al `LDA` inmediatamente siguiente.

El simulador integrado decodifica el texto al ejecutar ese `LDA`. Por eso las ramas y los ciclos muestran solo los mensajes de las instrucciones realmente alcanzadas. El `LDA` conserva el valor del acumulador y no genera una salida numérica ficticia. Los comentarios de texto se dividen en fragmentos para que ninguna línea supere el límite de 121 bytes que usa el lector de referencia en C.

La TM original ignora las líneas cuyo primer carácter no blanco es `*`. Acepta y ejecuta los archivos generados, pero no interpreta los metadatos: en su interfaz se ven únicamente los resultados de las instrucciones `OUT`, como antes. El simulador integrado muestra los literales junto con las salidas numéricas y permite ver un mensaje antes de solicitar cada entrada. La representación numérica de reales y la escala de punto fijo x1000 no cambian.
