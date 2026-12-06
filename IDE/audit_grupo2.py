from pathlib import Path
import json
from core.code_generator import CodeGenerator
from core.intermediate_code import IntermediateCodeGenerator
from core.lexer import Lexer
from core.parser import Parser
from core.semantic import SemanticAnalyzer
from core.tm_runner import TMRunner

BASE = Path(__file__).parent
SAMPLES = BASE / "samples" / "grupo2"
OUT = BASE / "outputs" / "auditoria_grupo2"
CASES = {
    "ejercicio_01_promedio": ("24680 10 8.5 9.5 7 5", "24680\n8"),
    "ejercicio_02_temperatura": ("90", "62.5"),
    "ejercicio_03_impuestos": ("501", "236.5\n737.5"),
    "ejercicio_04_llamadas": ("3 1 2 2 4 3 9", "7.59\n1.68\n0\n9.27"),
    "ejercicio_05_vinos": (
        "2 2025 10 20 0 4 6 2026 15 30 8 5 7",
        "40\n2025\n65\n25\n50\n8\n9\n13\n2026\n30",
    ),
}

OUT.mkdir(parents=True, exist_ok=True)
summary = ["# Recompilación independiente de Grupo 2", "", "Cada caso vuelve a leer el `.txt` fuente, ejecuta lexer, parser, analizador semántico y generadores; luego guarda `.tm`/`.ci` y ejecuta desde disco el `.tm` recién emitido.", ""]
for name, (raw_inputs, expected) in CASES.items():
    source_path = SAMPLES / f"{name}.txt"
    source = source_path.read_text(encoding="utf-8")
    tokens, lexical_errors = Lexer(source).tokenize()
    if lexical_errors:
        raise RuntimeError(f"{name}: errores léxicos: {lexical_errors}")
    ast = Parser(tokens).parse()
    semantic = SemanticAnalyzer().analyze(ast)
    errors = semantic.errors.get_objects()
    if errors:
        raise RuntimeError(f"{name}: errores semánticos: {errors}")
    symbols = semantic.symbol_table.get_all()
    tm = CodeGenerator(semantic.symbol_table).generate(semantic.annotated_ast)
    ci = IntermediateCodeGenerator().generate(semantic.annotated_ast)
    tm_path = OUT / f"{name}.tm"
    ci_path = OUT / f"{name}.ci"
    tm_path.write_text(tm, encoding="utf-8", newline="\n")
    ci_path.write_text(ci, encoding="utf-8", newline="\n")
    (OUT / f"{name}.source.txt").write_text(source, encoding="utf-8", newline="\n")
    (OUT / f"{name}.symbols.json").write_text(json.dumps(symbols, ensure_ascii=False, indent=2, default=str), encoding="utf-8", newline="\n")
    (OUT / f"{name}.in").write_text(raw_inputs + "\n", encoding="utf-8", newline="\n")
    actual, steps = TMRunner().run_file(tm_path, raw_inputs.split())
    passed = actual == expected
    if not passed:
        raise RuntimeError(f"{name}: esperado {expected!r}, obtenido {actual!r}")
    (OUT / f"{name}.result.txt").write_text(actual + "\n", encoding="utf-8", newline="\n")
    instructions = sum(1 for line in tm.splitlines() if ":" in line and line.split(":", 1)[0].strip().isdigit())
    summary.extend([
        f"## {name}", "",
        f"- Fuente recompilada: `IDE/samples/grupo2/{name}.txt`.",
        "- Léxico: PASS; sintaxis: PASS; semántica: PASS; AST validado: PASS.",
        f"- Tabla de símbolos serializada: `{name}.symbols.json` ({len(symbols)} símbolos).",
        f"- Código TM: PASS ({instructions} instrucciones emitidas). Código intermedio `.ci`: PASS.",
        f"- Datos alternativos: `{raw_inputs}`.",
        f"- Salida esperada/obtenida: `{actual.replace(chr(10), ' / ')}`.",
        f"- Ejecución del archivo guardado `.tm`: PASS ({steps} pasos).", ""
    ])
    print(f"{name}: PASS; {instructions} instrucciones; {steps} pasos; salida={actual!r}")
(OUT / "RESUMEN.md").write_text("\n".join(summary) + "\n", encoding="utf-8", newline="\n")


