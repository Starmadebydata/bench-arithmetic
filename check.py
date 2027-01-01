"""Execute the embedded examples in this workbook."""
from pathlib import Path

if __name__ == "__main__":
    for path in sorted(Path(__file__).parent.glob("[0-9]*.md")):
        print(path.name)
        code = path.read_text(encoding="utf-8").split("```python\n")[1].split("```")[0]
        exec(compile(code, path.name, "exec"), {})
