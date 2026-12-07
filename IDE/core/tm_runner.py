"""Small interpreter for the Louden TM text format used by this project."""

from decimal import Decimal, InvalidOperation
import base64
import json
import re


class TMExecutionError(RuntimeError):
    pass


class TMRunner:
    SCALE = 1000
    REGISTERS = 8
    MEMORY = 1024
    MAX_STEPS = 1_000_000

    def run_file(self, path, inputs=(), input_provider=None, output_callback=None):
        with open(path, "r", encoding="utf-8") as stream:
            return self.run(stream.read(), inputs, input_provider, output_callback)

    def run(self, program, inputs=(), input_provider=None, output_callback=None):
        instructions = []
        input_types = {}
        output_types = {}
        output_texts = {}
        next_input_type = "int"
        next_output_type = "int"
        next_output_text = None
        next_output_text_parts = None
        for raw_line in program.splitlines():
            line = raw_line.strip()
            if not line:
                continue
            if line.startswith("*"):
                marker = line[1:].strip()
                marker_upper = marker.upper()
                if marker_upper == "INPUT_TYPE REAL":
                    next_input_type = "real"
                elif marker_upper == "OUTPUT_TYPE REAL":
                    next_output_type = "real"
                elif marker_upper.startswith("OUTPUT_TEXT_B64 "):
                    try:
                        fields = marker.split(maxsplit=2)
                        _, sequence = fields[:2]
                        chunk = fields[2] if len(fields) > 2 else ""
                        part, total = (int(value) for value in sequence.split("/", 1))
                        if not 1 <= part <= total:
                            raise ValueError("secuencia fuera de rango")
                        if next_output_text_parts is None:
                            next_output_text_parts = {"total": total, "chunks": {}}
                        if next_output_text_parts["total"] != total:
                            raise ValueError("cantidad de partes inconsistente")
                        next_output_text_parts["chunks"][part] = chunk
                        if len(next_output_text_parts["chunks"]) == total:
                            encoded = "".join(next_output_text_parts["chunks"][i]
                                              for i in range(1, total + 1))
                            next_output_text = base64.b64decode(encoded, validate=True).decode("utf-8")
                            next_output_text_parts = None
                    except (ValueError, UnicodeDecodeError) as error:
                        raise TMExecutionError("Metadato OUTPUT_TEXT inválido") from error
                elif marker_upper.startswith("OUTPUT_TEXT "):
                    try:
                        next_output_text = json.loads(marker[len("OUTPUT_TEXT "):])
                    except (json.JSONDecodeError, TypeError) as error:
                        raise TMExecutionError("Metadato OUTPUT_TEXT inválido") from error
                continue
            match = re.fullmatch(r"(\d+)\s*:\s*([A-Za-z]+)\s+(.*)", line)
            if not match:
                raise TMExecutionError(f"Línea TM inválida: {raw_line}")
            address, op, operands = int(match.group(1)), match.group(2).upper(), match.group(3)
            if address != len(instructions):
                raise TMExecutionError(f"Dirección TM fuera de secuencia: {address}")
            nums = [int(x) for x in re.findall(r"-?\d+", operands)]
            if op in {"HALT", "IN", "OUT", "ADD", "SUB", "MUL", "DIV"}:
                if len(nums) != 3:
                    raise TMExecutionError(f"Operandos inválidos en {raw_line}")
                args = nums
            else:
                if len(nums) != 3:
                    raise TMExecutionError(f"Operandos inválidos en {raw_line}")
                args = nums
            instructions.append((op, args))
            if op == "IN":
                input_types[address] = next_input_type
                next_input_type = "int"
            if next_output_text is not None:
                output_texts[address] = next_output_text
                next_output_text = None
            if op == "OUT":
                output_types[address] = next_output_type
                next_output_type = "int"

        values = [str(value) for value in inputs]
        input_index = 0
        registers = [0] * self.REGISTERS
        memory = [0] * self.MEMORY
        memory[0] = self.MEMORY - 1
        output = []
        current_line = ""
        pc = 0
        steps = 0

        while 0 <= pc < len(instructions):
            steps += 1
            if steps > self.MAX_STEPS:
                raise TMExecutionError("Se excedió el límite de instrucciones (posible ciclo infinito)")
            address = pc
            op, (r, x, y) = instructions[address]
            pc += 1
            registers[7] = pc
            if address in output_texts:
                current_line += output_texts[address]
                if output_callback:
                    output_callback(output_texts[address])
            if op == "HALT":
                if current_line:
                    output.append(current_line)
                    if output_callback:
                        output_callback("\n")
                return "\n".join(output), steps
            if op == "IN":
                if input_provider is not None:
                    try:
                        supplied = input_provider(address, current_line)
                    except Exception:
                        raise
                    if supplied is None:
                        raise TMExecutionError("Ejecución cancelada al solicitar entrada")
                    raw_value = str(supplied)
                else:
                    if input_index >= len(values):
                        raise TMExecutionError(f"Faltan datos de entrada para la instrucción {address}")
                    raw_value = values[input_index]
                    input_index += 1
                try:
                    value = Decimal(raw_value.replace(",", "."))
                except InvalidOperation as error:
                    raise TMExecutionError(f"Entrada no numérica: {raw_value!r}") from error
                if not value.is_finite():
                    raise TMExecutionError("La entrada debe ser un número finito")
                if input_types.get(address) == "real":
                    registers[r] = int((value * self.SCALE).to_integral_value())
                else:
                    if value != value.to_integral_value():
                        raise TMExecutionError(f"Se esperaba un entero y se recibió {value}")
                    registers[r] = int(value)
                # Echo input only when an executed text output left a prompt
                # pending, matching an interactive terminal conversation.
                if current_line:
                    output.append(current_line + raw_value)
                    current_line = ""
                    if output_callback:
                        output_callback(raw_value + "\n")
            elif op == "OUT":
                value = registers[r]
                if output_types.get(address) == "real":
                    rendered = f"{Decimal(value) / self.SCALE:.3f}".rstrip("0").rstrip(".")
                    rendered = rendered if rendered not in {"-0", ""} else "0"
                else:
                    rendered = str(int(value))
                current_line += rendered
                output.append(current_line)
                current_line = ""
                if output_callback:
                    output_callback(rendered + "\n")
            elif op in {"ADD", "SUB", "MUL", "DIV"}:
                a, b = registers[x], registers[y]
                if op == "ADD":
                    registers[r] = a + b
                elif op == "SUB":
                    registers[r] = a - b
                elif op == "MUL":
                    registers[r] = a * b
                else:
                    if b == 0:
                        raise TMExecutionError(f"División entre cero en la instrucción {address}")
                    quotient = abs(a) // abs(b)
                    registers[r] = -quotient if (a < 0) != (b < 0) else quotient
            elif op in {"LD", "ST", "LDA", "LDC"}:
                if op == "LDC":
                    registers[r] = x
                elif op == "LDA":
                    registers[r] = x + registers[y]
                    if r == 7:
                        pc = registers[7]
                else:
                    location = x + registers[y]
                    if not 0 <= location < self.MEMORY:
                        raise TMExecutionError(f"Acceso a memoria inválido: {location}")
                    if op == "LD":
                        registers[r] = memory[location]
                    else:
                        memory[location] = registers[r]
            elif op in {"JLT", "JLE", "JGT", "JGE", "JEQ", "JNE"}:
                value = registers[r]
                take = {
                    "JLT": value < 0, "JLE": value <= 0,
                    "JGT": value > 0, "JGE": value >= 0,
                    "JEQ": value == 0, "JNE": value != 0,
                }[op]
                if take:
                    registers[7] = x + registers[y]
                    pc = registers[7]
            else:
                raise TMExecutionError(f"Operación TM desconocida: {op}")
        raise TMExecutionError("El contador del programa salió del código antes de HALT")
