#!/usr/bin/env python3
"""A verse with a line break can match a shelf verse: python3 tools/test_check_fr.py
Takes words() out of check_fr.py without running the check, which needs the private shelf."""
import ast, os, re

src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "check_fr.py"), encoding="utf-8").read()
fn = next(n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name == "words")
ns = {"re": re}
exec(compile(ast.Module(body=[fn], type_ignores=[]), "check_fr.py", "exec"), ns)
words = ns["words"]

shelf = "pour donner la connaissance du salut par le pardon"
for br in ("<br>", "<br/>", "<br />"):
    assert words(f"pour donner la connaissance du salut{br}par le pardon") == words(shelf), br
assert words('<span class="rl">Paix</span> à vous') == ["paix", "à", "vous"]
print("OK")
