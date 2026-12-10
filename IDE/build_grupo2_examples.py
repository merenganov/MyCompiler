"""Regenerate the Grupo 2 TM/CI listings and recorded reference runs."""

from pathlib import Path

from core.code_generator import CodeGenerator
from core.intermediate_code import IntermediateCodeGenerator
from core.lexer import Lexer
from core.parser import Parser
from core.semantic import SemanticAnalyzer
from core.tm_runner import TMRunner


SAMPLES = Path(__file__).parent / "samples" / "grupo2"
CASES = {
    "ejercicio_01_promedio": (
        "123456 80.5 90 100 70 89.5", "123456\n86"),
    "ejercicio_02_temperatura": ("80", "60"),
    "ejercicio_03_impuestos": ("600", "286\n886"),
    "ejercicio_04_llamadas": (
        "4 1 4 2 5 3 3 3 8", "10.62\n2.16\n0\n0\n12.78"),
    "ejercicio_05_vinos": (
        "3 2022 100 200 50 80 70 2023 150 350 0 90 110 "
        "2024 200 300 100 120 130",
        "500\n700\n2023\n850\n450\n850\n150\n290\n310\n2023\n350"),
}


def build_one(name, raw_inputs, expected):
    source_path = SAMPLES / f"{name}.txt"
    tokens, lexical_errors = Lexer(source_path.read_text(encoding="utf-8")).tokenize()
    if lexical_errors:
        raise RuntimeError(f"{name}: errores léxicos: {lexical_errors}")
    tree = Parser(tokens).parse()
    semantic = SemanticAnalyzer().analyze(tree)
    if semantic.errors.count():
        raise RuntimeError(f"{name}: errores semánticos: {semantic.errors.get_objects()}")
    tm_code = CodeGenerator(semantic.symbol_table).generate(semantic.annotated_ast)
    ci_code = IntermediateCodeGenerator().generate(semantic.annotated_ast)
    (SAMPLES / f"{name}.tm").write_text(tm_code, encoding="utf-8", newline="\n")
    (SAMPLES / f"{name}.ci").write_text(ci_code, encoding="utf-8", newline="\n")
    actual, steps = TMRunner().run_file(SAMPLES / f"{name}.tm", raw_inputs.split())
    status = "PASS" if actual == expected else "FAIL"
    contents = {
        ".in": raw_inputs + "\n",
        ".expected.txt": expected + "\n",
        ".result.txt": actual + "\n",
        ".status.txt": (
            f"{status}\nLéxico: OK\nSintáctico: OK\nSemántico: OK\n"
            f"Generación TM: OK\nEjecución TM: {steps} instrucciones\n"
        ),
    }
    for extension, content in contents.items():
        (SAMPLES / f"{name}{extension}").write_text(content, encoding="utf-8", newline="\n")
    if status != "PASS":
        raise RuntimeError(f"{name}: resultado esperado {expected!r}, obtenido {actual!r}")
    print(f"{name}: {status} ({steps} instrucciones)")


if __name__ == "__main__":
    for sample_name, (data, expected) in CASES.items():
        build_one(sample_name, data, expected)
