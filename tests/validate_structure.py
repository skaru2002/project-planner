from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
skill = root / "skills/project-planning"
required = ["SKILL.md", "README.md", "examples/mini-game.md"]
required += [f"modules/{i:02d}-{name}.md" for i, name in enumerate(("discovery","decisions","feasibility","specification","architecture","roadmap","review","finalize"), 1)]
required += [f"templates/{name}.md" for name in ("brief","plan","spec","state")]
for name in required:
    assert (skill / name).is_file(), name
assert (skill / "SKILL.md").read_text(encoding="utf-8").startswith("---\nname: project-planning\n")
for path in list(skill.rglob("*.md")) + [root / "README.md"]:
    for target in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
        if "://" in target or target.startswith("#"):
            continue
        assert (path.parent / target.split("#")[0]).exists(), (path, target)
print("Structure and relative Markdown links OK")
