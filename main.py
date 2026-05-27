#!/usr/bin/env python3
"""Smart Doc Agent - Auto-generate docs from code."""
import argparse, os
from pathlib import Path
from parser_mod import CodeParser
from doc_generator import DocGenerator

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--path", required=True)
    p.add_argument("--output", default="docs/")
    args = p.parse_args()
    parser = CodeParser()
    gen = DocGenerator(api_key=os.environ.get("MIMO_API_KEY", ""))
    source, output = Path(args.path), Path(args.output)
    output.mkdir(parents=True, exist_ok=True)
    for py_file in source.rglob("*.py"):
        if "__pycache__" in str(py_file): continue
        entities = parser.parse(py_file)
        doc = gen.generate(entities)
        (output / py_file.with_suffix(".md").name).write_text(doc)
        print(f"Generated: {output / py_file.with_suffix('.md').name}")

if __name__ == "__main__":
    main()
