"""Three-address code printer for the validated project AST."""

from core.token_type import TokenType


class IntermediateCodeGenerator:
    def __init__(self):
        self.lines = []
        self.temp = 0
        self.label = 0

    def generate(self, root):
        self.lines = ["; Código intermedio de tres direcciones"]
        self.temp = self.label = 0
        self._statement(root)
        return "\n".join(self.lines) + "\n"

    def _new_temp(self):
        self.temp += 1
        return f"t{self.temp}"

    def _new_label(self):
        self.label += 1
        return f"L{self.label}"

    def _statement(self, node):
        if node is None:
            return
        if node.name in {"PROGRAMA", "MAIN", "BLOQUE", "THEN", "ELSE", "CUERPO"}:
            for child in node.children:
                self._statement(child)
        elif node.name == "DECLARAR":
            for child in node.children:
                if child.name == "OPERADOR" and child.get_token_type() == TokenType.ASSIGN:
                    self._assignment(child)
        elif node.name == "OPERADOR" and node.get_token_type() == TokenType.ASSIGN:
            self._assignment(node)
        elif node.name == "OPERADOR" and node.get_token_type() in {TokenType.INCREMENT, TokenType.DECREMENT}:
            name = node.children[0].get_token_value()
            op = "+" if node.get_token_type() == TokenType.INCREMENT else "-"
            amount = "0.001" if node.children[0].get_annotation("type") == "real" else "1"
            self.lines.append(f"{name} = {name} {op} {amount}")
        elif node.name == "CIN":
            for child in node.children:
                self.lines.append(f"read {child.get_token_value()}")
        elif node.name == "COUT":
            for child in node.children:
                if child.name == "CADENA":
                    import json
                    value = json.dumps(str(child.get_token_value()), ensure_ascii=False)
                    self.lines.append(f"print_text {value}")
                else:
                    self.lines.append(f"print {self._expression(child)}")
        elif node.name == "IF":
            condition = next(c for c in node.children if c.name == "CONDICION")
            then_branch = next(c for c in node.children if c.name == "THEN")
            else_branch = next((c for c in node.children if c.name == "ELSE"), None)
            alternative = self._new_label()
            end = self._new_label()
            self.lines.append(f"ifFalse {self._expression(condition.children[0])} goto {alternative}")
            self._statement(then_branch)
            if else_branch:
                self.lines.append(f"goto {end}")
            self.lines.append(f"{alternative}:")
            if else_branch:
                self._statement(else_branch)
                self.lines.append(f"{end}:")
        elif node.name == "WHILE":
            condition = next(c for c in node.children if c.name == "CONDICION")
            body = next(c for c in node.children if c.name != "CONDICION")
            start, end = self._new_label(), self._new_label()
            self.lines.append(f"{start}:")
            self.lines.append(f"ifFalse {self._expression(condition.children[0])} goto {end}")
            self._statement(body)
            self.lines.extend((f"goto {start}", f"{end}:"))
        elif node.name in {"DO_WHILE", "DO_UNTIL"}:
            body = next(c for c in node.children if c.name != "CONDICION")
            condition = next(c for c in node.children if c.name == "CONDICION")
            start = self._new_label()
            self.lines.append(f"{start}:")
            self._statement(body)
            op = "ifTrue" if node.name == "DO_WHILE" else "ifFalse"
            self.lines.append(f"{op} {self._expression(condition.children[0])} goto {start}")

    def _assignment(self, node):
        target, value = node.children
        self.lines.append(f"{target.get_token_value()} = {self._expression(value)}")

    def _expression(self, node):
        if node.name in {"NUMERO", "IDENTIFICADOR"}:
            return str(node.get_token_value())
        if node.name == "OPERADOR" and len(node.children) == 1:
            return f"{node.get_token_value()}{self._expression(node.children[0])}"
        if node.name == "OPERADOR" and len(node.children) == 2:
            left, right = (self._expression(child) for child in node.children)
            token = node.get_token_type()
            op = {
                TokenType.PLUS: "+", TokenType.MINUS: "-", TokenType.STAR: "*",
                TokenType.SLASH: "/", TokenType.MODULO: "%", TokenType.POWER: "^",
                TokenType.LESS: "<", TokenType.LESS_EQUAL: "<=", TokenType.GREATER: ">",
                TokenType.GREATER_EQUAL: ">=", TokenType.EQUAL: "==",
                TokenType.NOT_EQUAL: "!=", TokenType.AND: "&&", TokenType.OR: "||",
            }.get(token)
            if op is None:
                raise ValueError(f"Operador sin traducción a .ci: {token}")
            temp = self._new_temp()
            self.lines.append(f"{temp} = {left} {op} {right}")
            return temp
        raise ValueError(f"Expresión no soportada en código intermedio: {node.name}")
