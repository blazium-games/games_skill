import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from validate_packs import outside_links  # noqa: E402


class OutsideLinks(unittest.TestCase):
    def check(self, text):
        with tempfile.TemporaryDirectory() as folder:
            skill = Path(folder) / "one"
            (skill / "references").mkdir(parents=True)
            (skill / "references" / "tools.md").write_text(text, encoding="utf-8")
            return outside_links(skill)

    def test_refuses_other_skills_and_docs(self):
        self.assertEqual(len(self.check("[a](../../two/SKILL.md) [b](../../../docs/x.md#y)")), 2)

    def test_accepts_links_inside_and_on_the_web(self):
        self.assertEqual(self.check("[a](../SKILL.md) [b](#top) [c](https://docs.blazium.games/docs/mcp) [d](./x.md)"), [])


if __name__ == "__main__":
    unittest.main()
