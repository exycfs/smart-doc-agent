"""AST-based Python code parser."""
import ast
from dataclasses import dataclass, field
from pathlib import Path

@dataclass
class FunctionInfo:
    name: str; args: list; docstring: str = ""; lineno: int = 0; is_async: bool = False

@dataclass
class ClassInfo:
    name: str; bases: list; methods: list = field(default_factory=list); docstring: str = ""; lineno: int = 0

class CodeParser:
    def parse(self, filepath: Path) -> dict:
        tree = ast.parse(filepath.read_text())
        return {
            "file": str(filepath),
            "functions": [self._fi(n) for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))],
            "classes": [self._ci(n) for n in ast.walk(tree) if isinstance(n, ast.ClassDef)]
        }
    def _fi(self, n):
        return FunctionInfo(n.name, [a.arg for a in n.args.args], ast.get_docstring(n) or "", n.lineno, isinstance(n, ast.AsyncFunctionDef))
    def _ci(self, n):
        return ClassInfo(n.name, [getattr(b,"id","?") for b in n.bases], [self._fi(m) for m in n.body if isinstance(m, (ast.FunctionDef, ast.AsyncFunctionDef))], ast.get_docstring(n) or "", n.lineno)
