import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
from main import export, MATH


class EquationTest(unittest.TestCase):
    def test_structure(self):
        with TemporaryDirectory() as folder:
            target = Path(folder) / "test.docx"
            for latex, tag in [(r"x=\frac{a+b}{2}", "f"), (r"\sqrt{x}", "rad"),
                               (r"x^2", "sSup"), (r"\int_0^1 x\,dx", "nary")]:
                with self.subTest(latex=latex):
                    export(latex, target)
                    with ZipFile(target) as doc:
                        root = ET.fromstring(doc.read("word/document.xml"))
                    self.assertIsNotNone(root.find(".//" + MATH + tag))
            with self.assertRaises(ValueError):
                export(r"\unknownmacroxyz{x}", target)


if __name__ == "__main__":
    unittest.main()
