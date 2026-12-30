"""Contract tests for repository governance and maintenance tooling."""

from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _load_tool(name: str):
    path = ROOT / "tools" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class RepoContractTest(unittest.TestCase):
    def test_governance_files_present_and_single_instruction_file(self) -> None:
        required = [
            "README.md",
            "README.en.md",
            "LICENSE",
            "AGENTS.md",
            "CONTRIBUTING.md",
            "SECURITY.md",
            "CODE_OF_CONDUCT.md",
            "CHANGELOG.md",
            "CHANGELOG.en.md",
            "ROADMAP.md",
            "NOTICE.md",
            ".gitignore",
            ".gitattributes",
            ".editorconfig",
            "pyproject.toml",
            ".cursor/rules/no-upstream-pr.mdc",
            ".github/dependabot.yml",
            ".github/ISSUE_TEMPLATE/config.yml",
            ".github/pull_request_template.md",
            ".github/workflows/ci.yml",
            ".github/workflows/codeql.yml",
            "docs/DECISIONS.md",
            "docs/DEVELOPMENT.md",
            "tools/check_links.py",
            "tools/dev_check.ps1",
        ]
        for rel in required:
            self.assertTrue((ROOT / rel).is_file(), f"missing {rel}")
        rule = (ROOT / ".cursor" / "rules" / "no-upstream-pr.mdc").read_text(encoding="utf-8")
        self.assertIn("SanHsien/fullstack-security-audit", rule)
        self.assertFalse((ROOT / "CLAUDE.md").exists())
        self.assertFalse((ROOT / "GEMINI.md").exists())

    def test_check_links_handles_fences_images_and_escaping(self) -> None:
        mod = _load_tool("check_links")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "target.md").write_text("# Target\n", encoding="utf-8")
            good = root / "good.md"
            good.write_text(
                "[ok](target.md) [ext](https://example.com) [sec](#h)\n"
                "```markdown\n[fake](missing.md)\n```\n",
                encoding="utf-8",
            )
            self.assertEqual(mod.check_document(good, root), [])
            bad = root / "bad.md"
            bad.write_text("[miss](none.md) [esc](../out.md) ![img](nope.png)\n", encoding="utf-8")
            self.assertEqual(len(mod.check_document(bad, root)), 3)


if __name__ == "__main__":
    unittest.main()
