"""Text emitter for the integer Tiny Machine instruction format."""


class CodeEmitter:
    AC = 0
    AC1 = 1
    GP = 5
    MP = 6
    PC = 7

    def __init__(self):
        self.instructions = []
        self.comments = {}

    @property
    def location(self):
        return len(self.instructions)

    def emit_comment(self, text):
        self.comments.setdefault(self.location, []).append(str(text))

    def emit_ro(self, op, r, s=0, t=0, comment=None):
        return self._emit(op, (int(r), int(s), int(t)), comment)

    def emit_rm(self, op, r, d, s, comment=None):
        return self._emit(op, (int(r), int(d), int(s)), comment)

    def emit_skip(self):
        address = self.location
        self.instructions.append(None)
        return address

    def emit_abs(self, op, r, target, comment=None, base=PC):
        address = self.location
        return self.emit_rm(op, r, int(target) - (address + 1), base, comment)

    def patch_abs(self, address, op, r, target, comment=None, base=PC):
        if not 0 <= address < len(self.instructions):
            raise ValueError(f"Invalid instruction patch address {address}")
        displacement = int(target) - (address + 1)
        self.instructions[address] = (op.upper(), (int(r), displacement, int(base)))
        if comment:
            self.comments.setdefault(address, []).append(str(comment))

    def _emit(self, op, args, comment=None):
        address = self.location
        self.instructions.append((op.upper(), args))
        if comment:
            self.comments.setdefault(address, []).append(str(comment))
        return address

    def render(self):
        lines = []
        for address, instruction in enumerate(self.instructions):
            for comment in self.comments.get(address, ()):
                lines.append(f"* {comment}")
            if instruction is None:
                raise ValueError(f"Unpatched TM instruction at address {address}")
            op, args = instruction
            if op in {"HALT", "IN", "OUT", "ADD", "SUB", "MUL", "DIV"}:
                operands = f"{args[0]},{args[1]},{args[2]}"
            else:
                operands = f"{args[0]},{args[1]}({args[2]})"
            lines.append(f"{address:3d}: {op:>5s} {operands}")
        return "\n".join(lines) + "\n"

    def write(self, path):
        with open(path, "w", encoding="utf-8", newline="\n") as stream:
            stream.write(self.render())
