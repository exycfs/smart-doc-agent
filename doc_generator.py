"""Generate documentation from parsed code entities."""
class DocGenerator:
    def __init__(self, api_key=""): self.client = None
    def generate(self, entities, format="markdown"):
        lines = [f"# Documentation: {entities['file']}\n"]
        for cls in entities.get("classes", []):
            lines.append(f"## Class: `{cls.name}`")
            if cls.bases: lines.append(f"**Inherits:** {', '.join(cls.bases)}")
            if cls.docstring: lines.append(f"\n{cls.docstring}\n")
            for m in cls.methods:
                lines.append(f"- `{'async ' if m.is_async else ''}{m.name}({', '.join(m.args)})` — {m.docstring.split('.')[0] if m.docstring else 'No description'}")
        for func in entities.get("functions", []):
            if func.name.startswith("_"): continue
            lines.append(f"### `{func.name}({', '.join(func.args)})`")
            if func.docstring: lines.append(f"\n{func.docstring}\n")
        return "\n".join(lines)
