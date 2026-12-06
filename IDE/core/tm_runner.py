"""Small interpreter for the Louden TM text format used by this project."""

from decimal import Decimal, InvalidOperation
import re


class TMExecutionError(RuntimeError):
    pass


class TMRunner:
    SCALE = 1000
    REGISTERS = 8
    MEMORY = 1024
    MAX_STEPS = 1_000_000

    def run_file(self, path, inputs=()):
        with open(path, "r", encoding="utf-8") as stream:
            return self.run(stream.read(), inputs)

    def run(self, program, inputs=()):
        instructions = []
        input_types = {}
        output_types = {}
        next_input_type = "int"
        next_output_type = "int"
        for raw_line in program.splitlines():
            line = raw_line.strip()
            if not line:
                continue
            if line.startswith("*"):
                marker = line[1:].strip().upper()
                if marker == "INPUT_TYPE REAL":
                    next_input_type = "real"
                elif marker == "OUTPUT_TYPE REAL":
                    next_output_type = "real"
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
            if op == "OUT":
                output_types[address] = next_output_type
                next_output_type = "int"

        values = [str(value) for value in inputs]
        input_index = 0
        registers = [0] * self.REGISTERS
        memory = [0] * self.MEMORY
        memory[0] = self.MEMORY - 1
        output = []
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
            if op == "HALT":
                return "\n".join(output), steps
            if op == "IN":
                if input_index >= len(values):
                    raise TMExecutionError(f"Faltan datos de entrada para la instrucción {address}")
                try:
                    value = Decimal(values[input_index].replace(",", "."))
                except InvalidOperation as error:
                    raise TMExecutionError(f"Entrada no numérica: {values[input_index]!r}") from error
                if not value.is_finite():
                    raise TMExecutionError("La entrada debe ser un número finito")
                if input_types.get(address) == "real":
                    registers[r] = int((value * self.SCALE).to_integral_value())
                else:
                    if value != value.to_integral_value():
                        raise TMExecutionError(f"Se esperaba un entero y se recibió {value}")
                    registers[r] = int(value)
                input_index += 1
            elif op == "OUT":
                value = registers[r]
                if output_types.get(address) == "real":
                    rendered = f"{Decimal(value) / self.SCALE:.3f}".rstrip("0").rstrip(".")
                    output.append(rendered if rendered not in {"-0", ""} else "0")
                else:
                    output.append(str(int(value)))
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
