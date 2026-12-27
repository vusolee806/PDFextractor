import argparse
import shutil
import subprocess
import tempfile
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET

MATH = "{http://schemas.openxmlformats.org/officeDocument/2006/math}"


def recognize(path):
    data = path.read_bytes()
    from rapid_latex_ocr import LaTeXOCR
    latex, _ = LaTeXOCR()(data)
    if not latex or not latex.strip():
        raise ValueError("OCR returned no formula.")
    return latex.strip()


def export(latex, target):
    latex = latex.strip()
    if not latex or "$" in latex:
        raise ValueError("Supply a single LaTeX expression without dollar signs.")
    pandoc = shutil.which("pandoc")
    if not pandoc:
        import pypandoc
        pandoc = pypandoc.get_pandoc_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target.parent) as folder:
        tmp = Path(folder) / "equation.docx"
        result = subprocess.run(
            [pandoc, "-f", "markdown-raw_tex-raw_html-raw_attribute",
             "--fail-if-warnings", "-o", str(tmp)],
            input=f"$${latex}$$\n", encoding="utf-8", capture_output=True,
            timeout=60)
        if result.returncode:
            raise ValueError(result.stderr)
        with ZipFile(tmp) as doc:
            root = ET.fromstring(doc.read("word/document.xml"))
        equations = root.findall(".//" + MATH + "oMath")
        if len(equations) != 1 or not equations[0].findall(".//" + MATH + "t"):
            raise ValueError("Expected one editable Word equation.")
        tmp.replace(target)


def main():
    parser = argparse.ArgumentParser(description="One formula image or .tex file to Word")
    parser.add_argument("source", type=Path)
    parser.add_argument("-o", "--output", type=Path)
    args = parser.parse_args()
    src = args.source
    dest = args.output or Path("output") / (src.stem + ".docx")
    if dest.suffix.lower() != ".docx":
        parser.error("Output must end in .docx")
    if src.suffix.lower() == ".tex":
        latex = src.read_text(encoding="utf-8-sig").strip()
    else:
        latex = recognize(src)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.with_suffix(".tex").write_text(latex, encoding="utf-8")
    print("LaTeX:", latex)
    export(latex, dest)
    print(dest.resolve())


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        raise SystemExit(f"Conversion failed: {exc}") from exc

