import unittest
from pathlib import Path

from core.code_generator import CodeGenerationError, CodeGenerator
from core.intermediate_code import IntermediateCodeGenerator
from core.lexer import Lexer
from core.parser import Parser
from core.semantic import SemanticAnalyzer
from core.tm_runner import TMExecutionError, TMRunner


def compile_source(source):
    tokens, errors = Lexer(source).tokenize()
    if errors:
        raise AssertionError(f"Errores léxicos: {errors}")
    tree = Parser(tokens).parse()
    semantic = SemanticAnalyzer().analyze(tree)
    if semantic.errors.count():
        raise AssertionError("Errores semánticos: " + "; ".join(
            str(error) for error in semantic.errors.get_objects()))
    return semantic


def run_source(source, inputs=()):
    semantic = compile_source(source)
    tm = CodeGenerator(semantic.symbol_table).generate(semantic.annotated_ast)
    return TMRunner().run(tm, inputs)[0], tm, semantic


class TinyMachineBackendTests(unittest.TestCase):
    def test_text_output_events_follow_executed_tm_instructions(self):
        cases = [
            ('main { cout("Listo"); }', (), "Listo"),
            ('main { cout(23); }', (), "23"),
            ('main { real x=8.8; cout(x); }', (), "8.8"),
            ('main { cout("Valor: "); cout(23); cout(" unidades"); }', (),
             "Valor: 23\n unidades"),
            ('main { int x; cout("Dato: "); cin(x); cout("x="); cout(x); }',
             ("12",), "Dato: 12\nx=12"),
            ('main { if (1==1) { cout("si"); } else { cout("no"); } }', (), "si"),
            ('main { int i=0; while (i<2) { cout("v"); cout(i); i++; } }', (),
             "v0\nv1"),
            ('main { if (1==0) { cout("omitido"); } cout("visible"); }', (), "visible"),
        ]
        for source, inputs, expected in cases:
            with self.subTest(source=source):
                output, tm, _ = run_source(source, inputs)
                self.assertEqual(output, expected)
                if '"' in source:
                    self.assertIn("* OUTPUT_TEXT", tm)

    def test_output_text_metadata_is_bound_to_executed_instruction_and_input_order(self):
        source = 'main { int n; cout("Matricula: "); cin(n); cout(n); }'
        semantic = compile_source(source)
        tm = CodeGenerator(semantic.symbol_table).generate(semantic.annotated_ast)
        events = []
        output, _ = TMRunner().run(
            tm,
            input_provider=lambda address, prompt: events.append(("input", prompt)) or "123456",
            output_callback=lambda chunk: events.append(("output", chunk)),
        )
        self.assertEqual(output, "Matricula: 123456\n123456")
        self.assertEqual(events[0], ("output", "Matricula: "))
        self.assertEqual(events[1], ("input", "Matricula: "))

        # Reference TM skips '*' comments and sees only legal numeric instructions.
        numeric_lines = [line for line in tm.splitlines()
                         if line.strip() and not line.lstrip().startswith("*")]
        self.assertTrue(all(":" in line for line in numeric_lines))
        self.assertTrue(all(line.split(":", 1)[1].strip().split()[0] in {
            "LD", "ST", "LDA", "LDC", "IN", "OUT", "ADD", "SUB", "MUL", "DIV",
            "JLT", "JLE", "JGT", "JGE", "JEQ", "JNE", "HALT",
        } for line in numeric_lines))

    def test_long_unicode_text_metadata_is_chunked_for_reference_line_limit(self):
        message = "Información académica: " + ("áβ" * 140)
        output, tm, _ = run_source(f'main {{ cout("{message}"); }}')
        self.assertEqual(output, message)
        self.assertTrue(all(len(line.encode("utf-8")) < 121 for line in tm.splitlines()))
        self.assertGreater(tm.count("OUTPUT_TEXT_B64"), 1)

    def test_intermediate_code_represents_text_output(self):
        semantic = compile_source('main { cout("Ingrese dato: "); cout(7); }')
        code = IntermediateCodeGenerator().generate(semantic.annotated_ast)
        self.assertIn('print_text "Ingrese dato: "', code)
        self.assertIn('print 7', code)

    def test_updated_group2_exercise_one_from_gui_execution_path(self):
        from types import SimpleNamespace
        from unittest.mock import patch
        from ui.ide_window import IDEWindow

        source = (Path(__file__).parent / "samples" / "grupo2" /
                  "ejercicio_01_promedio.txt").read_text(encoding="utf-8")

        class Editor:
            def get(self, start, end):
                return source

        class Notebook:
            def select(self, value):
                pass

        class Panels:
            intermedio = "ci"
            codigo_tm = "tm"
            exec_out = "execution"
            results_notebook = Notebook()
            bottom_pane = Notebook()

            def __init__(self):
                self.values = {}

            def set_text(self, widget, value):
                self.values[widget] = value

        class Root:
            def update_idletasks(self):
                pass

        window = IDEWindow.__new__(IDEWindow)
        window.text_area = Editor()
        window.panels = Panels()
        window.state = SimpleNamespace(current_file="ejercicio_01_promedio.txt")
        window.root = Root()
        supplied = iter(("123456", "9", "8", "10", "8", "9"))
        prompts = []
        visible_before_dialog = []

        def askstring(title, prompt, parent=None):
            prompts.append(prompt)
            visible_before_dialog.append(window.panels.values.get(window.panels.exec_out, ""))
            return next(supplied)

        try:
            with patch("ui.ide_window.simpledialog.askstring", side_effect=askstring):
                window._ui_run()
            rendered = window.panels.values[window.panels.exec_out]
            self.assertIn("Ingrese matricula (6 digitos): 123456", rendered)
            self.assertIn("Matricula: 123456", rendered)
            self.assertIn("Promedio: 8.8", rendered)
            self.assertEqual(len(prompts), 6)
            self.assertIn("Ingrese la primera calificacion:", prompts[1])
            self.assertIn("Ingrese matricula (6 digitos): ", visible_before_dialog[0])
            self.assertIn("Ingrese la primera calificacion: ", visible_before_dialog[1])
        finally:
            for path in window._backend_paths():
                Path(path).unlink(missing_ok=True)

    def test_language_program_matrix(self):
        """Run 34 representative end-to-end source/data/result cases."""
        cases = [
            ("integer literal", "main { cout(7); }", (), "7"),
            ("precedence", "main { cout(2+3*4); }", (), "14"),
            ("parentheses", "main { cout((2+3)*4); }", (), "20"),
            ("addition", "main { int x=4; x=x+5; cout(x); }", (), "9"),
            ("subtraction", "main { cout(12-7); }", (), "5"),
            ("multiplication", "main { cout(6*7); }", (), "42"),
            ("fixed point division", "main { real x=9/4; cout(x); }", (), "2.25"),
            ("modulo", "main { cout(17%5); }", (), "2"),
            ("integer power", "main { cout(2^5); }", (), "32"),
            ("unary negative", "main { cout(-8); }", (), "-8"),
            ("postfix increment", "main { int x=2; x++; cout(x); }", (), "3"),
            ("prefix decrement", "main { int x=2; --x; cout(x); }", (), "1"),
            ("true if", "main { int x=0; if (2>1) { x=1; } cout(x); }", (), "1"),
            ("false if else", "main { int x=0; if (2<1) { x=1; } else { x=2; } cout(x); }", (), "2"),
            ("nested if", "main { int x=0; if (1==1) { if (2==2) { x=3; } } cout(x); }", (), "3"),
            ("while", "main { int x=0; while (x<5) { x++; } cout(x); }", (), "5"),
            ("do until", "main { int x=0; do { x++; } until (x==3); cout(x); }", (), "3"),
            ("do while", "main { int x=0; do { x++; } while (x<3); cout(x); }", (), "3"),
            ("less than", "main { if (1<2) { cout(1); } }", (), "1"),
            ("less equal", "main { if (2<=2) { cout(1); } }", (), "1"),
            ("greater than", "main { if (3>2) { cout(1); } }", (), "1"),
            ("greater equal", "main { if (2>=2) { cout(1); } }", (), "1"),
            ("equal", "main { if (2==2) { cout(1); } }", (), "1"),
            ("not equal", "main { if (2!=3) { cout(1); } }", (), "1"),
            ("logical and", "main { if ((1<2)&&(3>=3)) { cout(1); } }", (), "1"),
            ("logical or", "main { if ((1>2)||(3>=3)) { cout(1); } }", (), "1"),
            ("logical not", "main { if (!(1>2)) { cout(1); } }", (), "1"),
            ("real literal", "main { real x=4.125; cout(x); }", (), "4.125"),
            ("mixed promotion", "main { real x=2+0.5; cout(x); }", (), "2.5"),
            ("integer input", "main { int x; cin(x); cout(x); }", ("12",), "12"),
            ("real input", "main { real x; cin(x); cout(x); }", ("1.375",), "1.375"),
            ("multiple inputs", "main { int x,y; cin(x,y); cout(x+y); }", ("4", "9"), "13"),
            ("fixed point multiply", "main { real x=2.5*2; cout(x); }", (), "5"),
            ("fixed point sum", "main { real x=0.1+0.2; cout(x); }", (), "0.3"),
            ("shadowed scopes", "main { int x=1; { int x=2; cout(x); } cout(x); }", (), "2\n1"),
        ]
        self.assertGreaterEqual(len(cases), 30)
        for name, source, inputs, expected in cases:
            with self.subTest(case=name):
                output, tm, semantic = run_source(source, inputs)
                self.assertEqual(output, expected)
                self.assertIn("HALT", tm)
                self.assertIsNotNone(semantic.symbol_table)

    def test_group2_examples_and_their_reference_inputs(self):
        from pathlib import Path

        samples = Path(__file__).parent / "samples" / "grupo2"
        cases = [
            ("ejercicio_01_promedio", "123456 9 8 10 8 9",
             "Ingrese matricula (6 digitos): 123456\nIngrese la primera calificacion: 9\n"
             "Ingrese la segunda calificacion: 8\nIngrese la tercera calificacion: 10\n"
             "Ingrese la cuarta calificacion: 8\nIngrese la quinta calificacion: 9\n"
             "Matricula: 123456\nPromedio: 8.8"),
            ("ejercicio_02_temperatura", "80", "60"),
            ("ejercicio_03_impuestos", "600", "286\n886"),
            ("ejercicio_04_llamadas", "4 1 4 2 5 3 3 3 8",
             "10.62\n2.16\n0\n0\n12.78"),
            ("ejercicio_05_vinos",
             "3 2022 100 200 50 80 70 2023 150 350 0 90 110 2024 200 300 100 120 130",
             "500\n700\n2023\n850\n450\n850\n150\n290\n310\n2023\n350"),
        ]
        for name, raw_inputs, expected in cases:
            with self.subTest(program=name):
                source = (samples / f"{name}.txt").read_text(encoding="utf-8")
                semantic = compile_source(source)
                tm = CodeGenerator(semantic.symbol_table).generate(semantic.annotated_ast)
                output, _ = TMRunner().run_file(samples / f"{name}.tm", raw_inputs.split())
                self.assertEqual(output, expected)
                self.assertIn("HALT", tm)

    def test_temperature_selects_valid_inputs_and_rejects_negative(self):
        source = (Path(__file__).parent / "samples" / "grupo2" /
                  "ejercicio_02_temperatura.txt").read_text(encoding="utf-8")
        semantic = compile_source(source)
        tm = CodeGenerator(semantic.symbol_table).generate(semantic.annotated_ast)
        self.assertRegex(tm, r"\bJGE\b")
        self.assertRegex(tm, r"\bJEQ\b")
        ci = IntermediateCodeGenerator().generate(semantic.annotated_ast)
        self.assertIn("ifFalse", ci)
        self.assertIn("goto L", ci)
        cases = [("80", "60"), ("100", "65"), ("90", "62.5"),
                 ("0", "40"), ("-5", "-1")]
        for raw_input, expected in cases:
            with self.subTest(sonidos=raw_input):
                output, _ = TMRunner().run(tm, (raw_input,))
                self.assertEqual(output, expected)

    def test_first_fifty_local_calls_are_free(self):
        source = (Path(__file__).parent / "samples" / "grupo2" /
                  "ejercicio_04_llamadas.txt").read_text(encoding="utf-8")
        raw_inputs = ["51"] + [part for _ in range(51) for part in ("3", "1")]
        output, _, _ = run_source(source, raw_inputs)
        costs = output.splitlines()
        self.assertEqual(len(costs), 52)
        self.assertEqual(costs[:50], ["0"] * 50)
        self.assertEqual(costs[50:], ["0.6", "0.6"])

    def test_tax_thresholds(self):
        source = (Path(__file__).parent / "samples" / "grupo2" /
                  "ejercicio_03_impuestos.txt").read_text(encoding="utf-8")
        cases = [("10", "0\n10"), ("20", "0\n20"), ("30", "3\n33"),
                 ("40", "6\n46"), ("500", "190\n690"),
                 ("501", "236.5\n737.5")]
        for data, expected in cases:
            with self.subTest(price=data):
                output, _, _ = run_source(source, (data,))
                self.assertEqual(output, expected)

    def test_wine_zero_tie_and_decimal_cases(self):
        source = (Path(__file__).parent / "samples" / "grupo2" /
                  "ejercicio_05_vinos.txt").read_text(encoding="utf-8")
        cases = [
            ("1 1999 0 0 0 0 0", "0\n1999\n0\n0\n0\n0\n0\n1999\n0"),
            ("2 2020 1 10 1 1 1 2021 2 10 2 2 2",
             "14\n18\n3\n20\n3\n3\n3\n2020\n10"),
            ("1 2025 1.25 2.5 0 3.25 4",
             "11\n2025\n1.25\n2.5\n0\n3.25\n4\n2025\n2.5"),
        ]
        for data, expected in cases:
            with self.subTest(data=data):
                output, _, _ = run_source(source, data.split())
                self.assertEqual(output, expected)

    def test_ide_backend_writes_and_executes_fresh_tm_file(self):
        from types import SimpleNamespace
        from ui.ide_window import IDEWindow

        class Editor:
            def __init__(self, source):
                self.source = source

            def get(self, start, end):
                return self.source

        class Notebook:
            def __init__(self):
                self.selection = None

            def select(self, value):
                self.selection = value

        class Panels:
            def __init__(self):
                self.intermedio = "ci"
                self.codigo_tm = "tm"
                self.exec_out = "execution"
                self.results_notebook = Notebook()
                self.bottom_pane = Notebook()
                self.values = {}

            def set_text(self, widget, value):
                self.values[widget] = value

        window = IDEWindow.__new__(IDEWindow)
        window.text_area = Editor("main { int value=2+3*4; cout(value); }")
        window.panels = Panels()
        window.state = SimpleNamespace(current_file="backend-ui-smoke.txt")
        window.root = None
        tm_path, ci_path = window._backend_paths()
        try:
            tm = window._compile_backend()
            self.assertIsNotNone(tm)
            self.assertIn("HALT", Path(tm_path).read_text(encoding="utf-8"))
            self.assertIn("t1 = 3 * 4", Path(ci_path).read_text(encoding="utf-8"))
            window._ui_run()
            self.assertIn("14", window.panels.values[window.panels.exec_out])

            # A changed, still-valid source must replace the previous TM.
            window.text_area.source = "main { int value=8; cout(value); }"
            window._ui_run()
            self.assertIn("8", window.panels.values[window.panels.exec_out])
            self.assertNotIn("14", window.panels.values[window.panels.exec_out])

            # Lexical, syntax, and semantic failures all invalidate persisted code.
            for invalid_source in (
                "main { int x=@; }",
                "main { int x=; }",
                "main { missing=1; }",
            ):
                with self.subTest(source=invalid_source):
                    window.text_area.source = invalid_source
                    window._ui_run()
                    self.assertFalse(Path(tm_path).exists())
                    self.assertFalse(Path(ci_path).exists())
                    self.assertNotIn("14", window.panels.values[window.panels.exec_out])
                    self.assertNotIn("8", window.panels.values[window.panels.exec_out])
                    self.assertIn("falló la compilación actual",
                                  window.panels.values[window.panels.exec_out])
                    self.assertNotIn("HALT", window.panels.values[window.panels.codigo_tm])
        finally:
            Path(tm_path).unlink(missing_ok=True)
            Path(ci_path).unlink(missing_ok=True)

    def test_zero_division_is_runtime_error(self):
        semantic = compile_source("main { int a,b,x; cin(a,b); x=a/b; cout(x); }")
        tm = CodeGenerator(semantic.symbol_table).generate(semantic.annotated_ast)
        with self.assertRaisesRegex(TMExecutionError, "cero"):
            TMRunner().run(tm, ("4", "0"))

    def test_lexical_error_stops_compilation(self):
        _, errors = Lexer("main { int x = @; }").tokenize()
        self.assertTrue(errors)

    def test_syntax_error_stops_compilation(self):
        tokens, errors = Lexer("main { int x = ; }").tokenize()
        self.assertFalse(errors)
        with self.assertRaises(Exception):
            Parser(tokens).parse()

    def test_semantic_error_stops_generation(self):
        tokens, _ = Lexer("main { missing=2; }").tokenize()
        result = SemanticAnalyzer().analyze(Parser(tokens).parse())
        self.assertGreater(result.errors.count(), 0)
        with self.assertRaises(CodeGenerationError):
            CodeGenerator(result.symbol_table).generate(result.annotated_ast)

    def test_intermediate_code_is_generated_from_same_tree(self):
        result = compile_source("main { int x=1; x=x+2; cout(x); }")
        code = IntermediateCodeGenerator().generate(result.annotated_ast)
        self.assertIn("t1 = x + 2", code)
        self.assertIn("x = t1", code)

    def test_generated_jumps_are_fully_patched(self):
        _, tm, _ = run_source("main { int x=0; if (x==0) { x=1; } cout(x); }")
        self.assertNotIn("None", tm)
        addresses = [int(line.split(":", 1)[0].strip()) for line in tm.splitlines()
                     if ":" in line and not line.lstrip().startswith("*")]
        self.assertEqual(addresses, list(range(len(addresses))))

    def test_real_division_rejects_zero_at_runtime(self):
        result = compile_source("main { real a,b,x; cin(a,b); x=a/b; cout(x); }")
        tm = CodeGenerator(result.symbol_table).generate(result.annotated_ast)
        with self.assertRaisesRegex(TMExecutionError, "cero"):
            TMRunner().run(tm, ("1", "0"))


if __name__ == "__main__":
    unittest.main()
