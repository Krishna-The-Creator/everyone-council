import pathlib
import re
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.dont_write_bytecode = True


class PortableTest(unittest.TestCase):
    def test_prompt_file_matches_the_skill(self):
        import build_prompt
        current = (ROOT / "PROMPT.md").read_text(encoding="utf-8")
        self.assertEqual(current, build_prompt.build(), "run: python3 build_prompt.py")

    def test_every_referenced_file_exists(self):
        skill = next((ROOT / "skills").iterdir())
        for doc in skill.rglob("*.md"):
            for ref in re.findall(r"\b(?:references/)?(protocol|research|members|global)\.md", doc.read_text(encoding="utf-8")):
                self.assertTrue((skill / "references" / f"{ref}.md").is_file(), f"{doc.name} -> {ref}.md")


if __name__ == "__main__":
    unittest.main()
