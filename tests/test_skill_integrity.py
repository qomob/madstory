import json
import posixpath
import re
import struct
import unittest
from pathlib import Path, PurePosixPath
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]


def parse_skill_frontmatter(text):
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise AssertionError("SKILL.md missing opening frontmatter delimiter")
    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        raise AssertionError("SKILL.md missing closing frontmatter delimiter")

    scalars = {}
    lists = {}
    current_list = None
    for line in lines[1:end_idx]:
        if not line.strip() or line.strip().startswith("#"):
            continue
        item_match = re.match(r"^\s+-\s+(.+)$", line)
        if item_match and current_list is not None:
            lists[current_list].append(item_match.group(1).strip())
            continue
        key_match = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if key_match:
            key, val = key_match.group(1), key_match.group(2).strip()
            if not val:
                lists[key] = []
                current_list = key
            else:
                current_list = None
                if (val.startswith('"') and val.endswith('"')) or (
                    val.startswith("'") and val.endswith("'")
                ):
                    val = val[1:-1]
                scalars[key] = val
    return scalars, lists


def strip_code_from_markdown(text):
    kept = []
    fence = None
    for line in text.splitlines():
        match = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if match:
            mark, rest = match.groups()
            if fence is None:
                fence = mark
                continue
            if mark[0] == fence[0] and len(mark) >= len(fence) and not rest.strip():
                fence = None
                continue
        if fence is None:
            kept.append(re.sub(r"`[^`\n]+`", "", line))
    return "\n".join(kept)


class MadStoryIntegrityTests(unittest.TestCase):
    def test_skill_frontmatter_and_referenced_files(self):
        skill_path = ROOT / "SKILL.md"
        self.assertTrue(skill_path.is_file(), "Missing SKILL.md")
        scalars, lists = parse_skill_frontmatter(skill_path.read_text(encoding="utf-8"))
        self.assertEqual(scalars.get("name"), "mad-story")
        self.assertEqual(scalars.get("version"), "3.8.0")
        self.assertTrue(scalars.get("description"))

        referenced = lists.get("references", []) + lists.get("assets", [])
        self.assertGreaterEqual(len(referenced), 12)
        for rel in referenced:
            target = ROOT / rel
            self.assertTrue(target.is_file(), f"Missing referenced file: {rel}")
            self.assertGreater(target.stat().st_size, 0, f"Empty referenced file: {rel}")

    def test_assets_validity(self):
        cheat_sheet = json.loads((ROOT / "assets/cheat_sheet.json").read_text(encoding="utf-8"))
        for key in (
            "ad_modes",
            "camera_language_presets",
            "lighting_atmosphere_presets",
            "sound_design_presets",
            "quality_guardrails",
        ):
            self.assertIn(key, cheat_sheet)

        html = (ROOT / "assets/storyboard_template.html").read_text(encoding="utf-8")
        self.assertIn("<!DOCTYPE html>", html)
        self.assertIn("</html>", html)

        self.assertTrue((ROOT / "assets/brand/qomob-logo.png").is_file(), "Missing QOMOB brand logo")
        self.assertFalse((ROOT / "assets/brand/skillbuddy-logo.png").exists(), "SkillBuddy logo should not be bundled")

        cover_path = ROOT / "assets/social-preview.png"
        self.assertTrue(cover_path.is_file(), "Missing cover image: assets/social-preview.png")
        cover_bytes = cover_path.read_bytes()
        self.assertTrue(cover_bytes.startswith(b"\x89PNG\r\n\x1a\n"))
        width, height = struct.unpack(">II", cover_bytes[16:24])
        self.assertEqual((width, height), (1280, 640))

    def test_bilingual_readmes_and_governance_exist(self):
        for rel in (
            "README.md",
            "README_EN.md",
            "CHANGELOG.md",
            "CONTRIBUTING.md",
            "SECURITY.md",
            "PRIVACY.md",
            "CODE_OF_CONDUCT.md",
        ):
            self.assertTrue((ROOT / rel).is_file(), f"Missing documentation file: {rel}")

        zh = (ROOT / "README.md").read_text(encoding="utf-8")
        en = (ROOT / "README_EN.md").read_text(encoding="utf-8")
        self.assertIn("README_EN.md", zh)
        self.assertIn("README.md", en)

    def test_markdown_relative_links_resolve(self):
        md_link = re.compile(r"!?\[[^\]]*\]\(([^)\n]+)\)")
        html_link = re.compile(r"""(?:href|src)\s*=\s*["']([^"']+)["']""", re.IGNORECASE)
        broken = []

        for md_file in sorted(ROOT.rglob("*.md")):
            rel_md = md_file.relative_to(ROOT).as_posix()
            stripped = strip_code_from_markdown(md_file.read_text(encoding="utf-8"))
            base_dir = PurePosixPath(rel_md).parent
            for raw in md_link.findall(stripped) + html_link.findall(stripped):
                target = raw.strip()
                if not target:
                    continue
                if target.startswith("<") and target.endswith(">"):
                    target = target[1:-1].strip()
                else:
                    target = re.split(r"\s+", target, maxsplit=1)[0]
                if not target or target.startswith("#"):
                    continue
                if target.lower().startswith(("http://", "https://", "mailto:", "tel:", "data:", "javascript:")):
                    continue
                if "{" in target and "}" in target:
                    continue
                clean = unquote(target.split("#", 1)[0].split("?", 1)[0].strip())
                if not clean:
                    continue
                joined = clean.lstrip("/") if clean.startswith("/") else (clean if str(base_dir) == "." else f"{base_dir}/{clean}")
                normalized = posixpath.normpath(joined)
                if normalized.startswith("..") or not (ROOT / normalized).exists():
                    broken.append(f"{rel_md} -> {raw}")

        self.assertEqual(broken, [], f"Broken relative Markdown links: {broken}")


if __name__ == "__main__":
    unittest.main()
