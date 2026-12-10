"""Generate TM and three-address code from a semantically validated AST."""

from core.code_emitter import CodeEmitter
from core.token_type import TokenType
import base64


class CodeGenerationError(ValueError):
    pass


class CodeGenerator:
    SCALE = 1000
    COMPARISONS = {
        TokenType.LESS: "JLT", TokenType.LESS_EQUAL: "JLE",
        TokenType.GREATER: "JGT", TokenType.GREATER_EQUAL: "JGE",
        TokenType.EQUAL: "JEQ", TokenType.NOT_EQUAL: "JNE",
    }

    def __init__(self, symbol_table):
        self.symbol_table = symbol_table
        self.emitter = CodeEmitter()
        self._temp_depth = 0

    def generate(self, root):
        if root is None or getattr(root, "name", None) != "PROGRAMA":
            raise CodeGenerationError("Se requiere el AST semántico PROGRAMA")
        self._validate(root)
        self.emitter.emit_comment("Tiny Machine code generated from validated AST")
        self.emitter.emit_rm("LD", CodeEmitter.MP, 0, CodeEmitter.AC,
                             "initialize temporary memory pointer")
        self.emitter.emit_ro("ST", CodeEmitter.AC, CodeEmitter.AC, CodeEmitter.AC,
                             "reserve TM memory location zero")
        for child in root.children:
            self._statement(child)
        self.emitter.emit_ro("HALT", 0, 0, 0)
        return self.emitter.render()

    def _validate(self, root):
        pending = [root]
        while pending:
            node = pending.pop()
            status = node.get_annotation("semantic_status")
            if status in {"error", "pending", "unsupported"}:
                raise CodeGenerationError(
                    f"El nodo {node.name} no está validado semánticamente ({status})"
                )
            pending.extend(node.children)

    def _address(self, node):
        address = node.get_annotation("address")
        if address is None:
            name = node.get_token_value()
            scope = node.get_annotation("scope")
            matches = [s for s in self.symbol_table.all_symbols
                       if s.name == name and s.scope == scope]
            if not matches:
                raise CodeGenerationError(f"No hay dirección para '{name}' ({scope})")
            address = matches[0].address
        return int(address)

    def _statement(self, node):
        if node is None:
            return
        if node.name in {"PROGRAMA", "MAIN", "BLOQUE", "THEN", "ELSE", "CUERPO"}:
            for child in node.children:
                self._statement(child)
            return
        if node.name == "DECLARAR":
            for child in node.children:
                if self._is_assignment(child):
                    self._assignment(child)
            return
        if node.name == "CIN":
            for target in node.children:
                address = self._address(target)
                kind = target.get_annotation("type")
                if kind == "real":
                    self.emitter.emit_comment("INPUT_TYPE real")
                self.emitter.emit_ro("IN", CodeEmitter.AC, 0, 0, "read input")
                self.emitter.emit_rm("ST", CodeEmitter.AC, address, CodeEmitter.GP,
                                     "store input")
            return
        if node.name == "COUT":
            for expression in node.children:
                if expression.name == "CADENA":
                    # Louden TM accepts '*' comment lines.  The integrated runner
                    # associates this metadata with the following executable LDA
                    # no-op, so control-flow decides visibility without making the
                    # reference simulator print a fabricated numeric value.
                    for metadata in self._output_text_metadata(expression.get_token_value()):
                        self.emitter.emit_comment(metadata)
                    self.emitter.emit_rm("LDA", CodeEmitter.AC, 0, CodeEmitter.AC,
                                         "text output metadata event")
                    continue
                self._expression(expression)
                if expression.get_annotation("type") == "real":
                    self.emitter.emit_comment("OUTPUT_TYPE real")
                self.emitter.emit_ro("OUT", CodeEmitter.AC, 0, 0, "write output")
            return
        if node.name == "IF":
            condition = next((c for c in node.children if c.name == "CONDICION"), None)
            then_branch = next((c for c in node.children if c.name == "THEN"), None)
            else_branch = next((c for c in node.children if c.name == "ELSE"), None)
            if condition is None or then_branch is None:
                raise CodeGenerationError("La estructura IF tiene una forma inválida")
            self._expression(condition.children[0])
            false_jump = self.emitter.emit_skip()
            self._statement(then_branch)
            if else_branch is None:
                self.emitter.patch_abs(false_jump, "JEQ", CodeEmitter.AC,
                                       self.emitter.location, "if false")
            else:
                end_jump = self.emitter.emit_skip()
                self.emitter.patch_abs(false_jump, "JEQ", CodeEmitter.AC,
                                       self.emitter.location, "if false")
                self._statement(else_branch)
                self.emitter.patch_abs(end_jump, "LDA", CodeEmitter.PC,
                                       self.emitter.location, "end if")
            return
        if node.name == "WHILE":
            condition = next((c for c in node.children if c.name == "CONDICION"), None)
            body = next((c for c in node.children if c.name != "CONDICION"), None)
            if condition is None or body is None:
                raise CodeGenerationError("La estructura WHILE tiene una forma inválida")
            start = self.emitter.location
            self._expression(condition.children[0])
            exit_jump = self.emitter.emit_skip()
            self._statement(body)
            self.emitter.emit_abs("LDA", CodeEmitter.PC, start, "repeat while")
            self.emitter.patch_abs(exit_jump, "JEQ", CodeEmitter.AC,
                                   self.emitter.location, "while false")
            return
        if node.name in {"DO_WHILE", "DO_UNTIL"}:
            body = next((c for c in node.children if c.name != "CONDICION"), None)
            condition = next((c for c in node.children if c.name == "CONDICION"), None)
            if body is None or condition is None:
                raise CodeGenerationError(f"La estructura {node.name} tiene una forma inválida")
            start = self.emitter.location
            self._statement(body)
            self._expression(condition.children[0])
            jump = "JNE" if node.name == "DO_WHILE" else "JEQ"
            self.emitter.emit_abs(jump, CodeEmitter.AC, start, "repeat post-test loop")
            return
        if self._is_assignment(node):
            self._assignment(node)
            return
        if node.name == "OPERADOR" and node.get_token_type() in {
                TokenType.INCREMENT, TokenType.DECREMENT}:
            self._update(node.children[0], node.get_token_type())
            return
        raise CodeGenerationError(f"Sentencia no soportada por TM: {node.name}")

    @staticmethod
    def _is_assignment(node):
        return (node is not None and node.name == "OPERADOR" and
                node.get_token_type() == TokenType.ASSIGN and len(node.children) == 2)

    def _assignment(self, node):
        target, value = node.children
        self._expression(value, force_real=target.get_annotation("type") == "real")
        self.emitter.emit_rm("ST", CodeEmitter.AC, self._address(target), CodeEmitter.GP,
                             "store assignment")

    @staticmethod
    def _output_text_metadata(value):
        encoded = base64.b64encode(str(value).encode("utf-8")).decode("ascii")
        chunks = [encoded[index:index + 80] for index in range(0, len(encoded), 80)] or [""]
        total = len(chunks)
        return [f"OUTPUT_TEXT_B64 {index}/{total} {chunk}"
                for index, chunk in enumerate(chunks, start=1)]

    def _update(self, target, token_type):
        amount = self.SCALE if target.get_annotation("type") == "real" else 1
        self.emitter.emit_rm("LD", CodeEmitter.AC, self._address(target), CodeEmitter.GP)
        self.emitter.emit_rm("LDC", CodeEmitter.AC1,
                             amount if token_type == TokenType.INCREMENT else -amount, 0)
        self.emitter.emit_ro("ADD", CodeEmitter.AC, CodeEmitter.AC, CodeEmitter.AC1)
        self.emitter.emit_rm("ST", CodeEmitter.AC, self._address(target), CodeEmitter.GP)

    def _push_ac(self):
        self._temp_depth += 1
        if self._temp_depth >= 1023:
            raise CodeGenerationError("Se agotó el espacio temporal de la TM")
        self.emitter.emit_rm("ST", CodeEmitter.AC, -self._temp_depth, CodeEmitter.MP)
        return self._temp_depth

    def _pop_ac1(self, depth):
        self.emitter.emit_rm("LD", CodeEmitter.AC1, -depth, CodeEmitter.MP)
        self._temp_depth -= 1

    def _as_real(self, node):
        if node.get_annotation("type") == "real":
            self._expression(node)
            return
        self._expression(node)
        self.emitter.emit_rm("LDC", CodeEmitter.AC1, self.SCALE, 0)
        self.emitter.emit_ro("MUL", CodeEmitter.AC, CodeEmitter.AC, CodeEmitter.AC1,
                             "promote integer to fixed point")

    def _expression(self, node, force_real=False):
        if node.name == "NUMERO":
            value = node.get_token_value()
            real = node.get_annotation("type") == "real" or force_real
            scaled = round(float(value) * self.SCALE) if real else int(value)
            self.emitter.emit_rm("LDC", CodeEmitter.AC, scaled, 0)
            return
        if node.name == "IDENTIFICADOR":
            name = node.get_token_value()
            if str(name).lower() in {"true", "false"}:
                self.emitter.emit_rm("LDC", CodeEmitter.AC,
                                     int(str(name).lower() == "true"), 0)
            else:
                self.emitter.emit_rm("LD", CodeEmitter.AC, self._address(node), CodeEmitter.GP)
                if force_real and node.get_annotation("type") == "int":
                    self.emitter.emit_rm("LDC", CodeEmitter.AC1, self.SCALE, 0)
                    self.emitter.emit_ro("MUL", CodeEmitter.AC, CodeEmitter.AC,
                                         CodeEmitter.AC1)
            return
        if node.name == "OPERADOR":
            token_type = node.get_token_type()
            if len(node.children) == 1:
                child = node.children[0]
                if token_type in {TokenType.INCREMENT, TokenType.DECREMENT}:
                    self._update(child, token_type)
                    return
                self._expression(child, force_real=force_real)
                if token_type == TokenType.MINUS:
                    depth = self._push_ac()
                    self.emitter.emit_rm("LDC", CodeEmitter.AC, 0, 0)
                    self.emitter.emit_rm("LD", CodeEmitter.AC1, -depth, CodeEmitter.MP)
                    self.emitter.emit_ro("SUB", CodeEmitter.AC, CodeEmitter.AC,
                                         CodeEmitter.AC1)
                    self._temp_depth -= 1
                elif token_type == TokenType.NOT:
                    self._booleanize("JEQ")
                return
            if len(node.children) == 2:
                self._binary(node, force_real)
                return
        raise CodeGenerationError(f"Expresión no soportada por TM: {node.name}")

    def _booleanize(self, true_op, invert=False):
        jump = self.emitter.emit_skip()
        self.emitter.emit_rm("LDC", CodeEmitter.AC, 1 if invert else 0, 0)
        end = self.emitter.emit_skip()
        self.emitter.patch_abs(jump, true_op, CodeEmitter.AC, self.emitter.location)
        self.emitter.emit_rm("LDC", CodeEmitter.AC, 0 if invert else 1, 0)
        self.emitter.patch_abs(end, "LDA", CodeEmitter.PC, self.emitter.location)

    def _binary(self, node, force_real=False):
        left, right = node.children
        op = node.get_token_type()
        if op == TokenType.AND:
            self._expression(left)
            false_left = self.emitter.emit_skip()
            self._expression(right)
            false_right = self.emitter.emit_skip()
            self.emitter.emit_rm("LDC", CodeEmitter.AC, 1, 0)
            end = self.emitter.emit_skip()
            false_target = self.emitter.location
            self.emitter.emit_rm("LDC", CodeEmitter.AC, 0, 0)
            end_target = self.emitter.location
            self.emitter.patch_abs(false_left, "JEQ", CodeEmitter.AC, false_target)
            self.emitter.patch_abs(false_right, "JEQ", CodeEmitter.AC, false_target)
            self.emitter.patch_abs(end, "LDA", CodeEmitter.PC, end_target)
            return
        if op == TokenType.OR:
            self._expression(left)
            true_left = self.emitter.emit_skip()
            self._expression(right)
            true_right = self.emitter.emit_skip()
            self.emitter.emit_rm("LDC", CodeEmitter.AC, 0, 0)
            end = self.emitter.emit_skip()
            true_target = self.emitter.location
            self.emitter.emit_rm("LDC", CodeEmitter.AC, 1, 0)
            end_target = self.emitter.location
            self.emitter.patch_abs(true_left, "JNE", CodeEmitter.AC, true_target)
            self.emitter.patch_abs(true_right, "JNE", CodeEmitter.AC, true_target)
            self.emitter.patch_abs(end, "LDA", CodeEmitter.PC, end_target)
            return
        real = force_real or node.get_annotation("type") == "real"
        if op in self.COMPARISONS:
            real = left.get_annotation("type") == "real" or right.get_annotation("type") == "real"
            self._expression(left, force_real=real)
            depth = self._push_ac()
            self._expression(right, force_real=real)
            self._pop_ac1(depth)
            self.emitter.emit_ro("SUB", CodeEmitter.AC, CodeEmitter.AC1, CodeEmitter.AC)
            self._booleanize(self.COMPARISONS[op])
            return
        if op not in {TokenType.PLUS, TokenType.MINUS, TokenType.STAR,
                      TokenType.SLASH, TokenType.MODULO, TokenType.POWER}:
            raise CodeGenerationError(f"Operador no soportado por TM: {op}")
        if op == TokenType.POWER:
            self._power(left, right, real)
            return
        self._expression(left, force_real=real)
        depth = self._push_ac()
        self._expression(right, force_real=real)
        arithmetic = {
            TokenType.PLUS: "ADD", TokenType.MINUS: "SUB",
            TokenType.STAR: "MUL", TokenType.SLASH: "DIV",
        }
        if op == TokenType.STAR and real:
            self._pop_ac1(depth)
            self.emitter.emit_ro("MUL", CodeEmitter.AC, CodeEmitter.AC1, CodeEmitter.AC)
            self.emitter.emit_rm("LDC", CodeEmitter.AC1, self.SCALE, 0)
            self.emitter.emit_ro("DIV", CodeEmitter.AC, CodeEmitter.AC, CodeEmitter.AC1,
                                 "rescale fixed-point product")
        elif op == TokenType.SLASH and real:
            self.emitter.emit_rm("ST", CodeEmitter.AC, -(depth + 1), CodeEmitter.MP)
            self.emitter.emit_rm("LD", CodeEmitter.AC1, -depth, CodeEmitter.MP)
            self.emitter.emit_rm("LDC", CodeEmitter.AC, self.SCALE, 0)
            self.emitter.emit_ro("MUL", CodeEmitter.AC, CodeEmitter.AC1, CodeEmitter.AC)
            self.emitter.emit_rm("ST", CodeEmitter.AC, -depth, CodeEmitter.MP)
            self.emitter.emit_rm("LD", CodeEmitter.AC1, -(depth + 1), CodeEmitter.MP)
            self.emitter.emit_rm("LD", CodeEmitter.AC, -depth, CodeEmitter.MP)
            self.emitter.emit_ro("DIV", CodeEmitter.AC, CodeEmitter.AC, CodeEmitter.AC1)
            self._temp_depth -= 1
        elif op == TokenType.MODULO:
            self._temp_depth += 1
            self.emitter.emit_rm("ST", CodeEmitter.AC, -(depth + 1), CodeEmitter.MP)
            self.emitter.emit_rm("LD", CodeEmitter.AC1, -depth, CodeEmitter.MP)
            self.emitter.emit_rm("LD", CodeEmitter.AC, -(depth + 1), CodeEmitter.MP)
            self.emitter.emit_ro("DIV", CodeEmitter.AC, CodeEmitter.AC1, CodeEmitter.AC)
            self._temp_depth += 1
            self.emitter.emit_rm("ST", CodeEmitter.AC, -(depth + 2), CodeEmitter.MP)
            self.emitter.emit_rm("LD", CodeEmitter.AC1, -(depth + 1), CodeEmitter.MP)
            self.emitter.emit_rm("LD", CodeEmitter.AC, -(depth + 2), CodeEmitter.MP)
            self.emitter.emit_ro("MUL", CodeEmitter.AC, CodeEmitter.AC, CodeEmitter.AC1)
            self.emitter.emit_rm("LD", CodeEmitter.AC1, -depth, CodeEmitter.MP)
            self.emitter.emit_ro("SUB", CodeEmitter.AC, CodeEmitter.AC1, CodeEmitter.AC)
        else:
            self._pop_ac1(depth)
            self.emitter.emit_ro(arithmetic[op], CodeEmitter.AC, CodeEmitter.AC1,
                                 CodeEmitter.AC)
        if op == TokenType.MODULO:
            self._temp_depth -= 3

    def _power(self, base_node, exponent_node, real):
        if exponent_node.get_annotation("type") == "real":
            raise CodeGenerationError("La TM solo admite exponentes enteros")
        self._expression(base_node, force_real=real)
        base_depth = self._push_ac()
        self._expression(exponent_node)
        exponent_depth = self._push_ac()
        result_depth = self._push_ac()
        self.emitter.emit_rm("LDC", CodeEmitter.AC, self.SCALE if real else 1, 0)
        self.emitter.emit_rm("ST", CodeEmitter.AC, -result_depth, CodeEmitter.MP)
        start = self.emitter.location
        self.emitter.emit_rm("LD", CodeEmitter.AC, -exponent_depth, CodeEmitter.MP)
        exit_jump = self.emitter.emit_skip()
        self.emitter.emit_rm("LD", CodeEmitter.AC, -result_depth, CodeEmitter.MP)
        self.emitter.emit_rm("LD", CodeEmitter.AC1, -base_depth, CodeEmitter.MP)
        self.emitter.emit_ro("MUL", CodeEmitter.AC, CodeEmitter.AC, CodeEmitter.AC1)
        if real:
            self.emitter.emit_rm("LDC", CodeEmitter.AC1, self.SCALE, 0)
            self.emitter.emit_ro("DIV", CodeEmitter.AC, CodeEmitter.AC, CodeEmitter.AC1)
        self.emitter.emit_rm("ST", CodeEmitter.AC, -result_depth, CodeEmitter.MP)
        self.emitter.emit_rm("LD", CodeEmitter.AC, -exponent_depth, CodeEmitter.MP)
        self.emitter.emit_rm("LDC", CodeEmitter.AC1, 1, 0)
        self.emitter.emit_ro("SUB", CodeEmitter.AC, CodeEmitter.AC, CodeEmitter.AC1)
        self.emitter.emit_rm("ST", CodeEmitter.AC, -exponent_depth, CodeEmitter.MP)
        self.emitter.emit_abs("LDA", CodeEmitter.PC, start, "next exponent step")
        self.emitter.patch_abs(exit_jump, "JLE", CodeEmitter.AC, self.emitter.location,
                               "non-positive exponent")
        self.emitter.emit_rm("LD", CodeEmitter.AC, -result_depth, CodeEmitter.MP)
        self._temp_depth -= 3
