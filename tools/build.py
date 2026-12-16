"""Produce a reproducible skills-only ZIP and one chat attachment. Standard library only."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/data-governance-lab"
SKILL = PLUGIN / "skills/run-lab"
CASES = ("dispatch", "board", "catalogue", "mandate", "migration", "reuse", "lume")
FILES = ["SKILL.md", "references/contract.md", "references/studio.md", "references/sources.md",
         *(f"references/{key}.json" for key in CASES)]


def build(out):
    out.mkdir(parents=True, exist_ok=True)
    with ZipFile(out / "data-governance-lab.zip", "w") as archive:
        for path in [PLUGIN / ".codex-plugin/plugin.json", PLUGIN / "assets/lab.png",
                     *(SKILL / f for f in FILES), ROOT / "LICENSE"]:
            entry = ZipInfo("LICENSE" if path == ROOT / "LICENSE" else path.relative_to(PLUGIN).as_posix())
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, path.read_bytes(), compress_type=ZIP_DEFLATED)
    sections = ["# Play Data Governance Lab",
                "Run the following guide. Default to Last Dispatch. Use only one case at a time. "
                "Stop after the opening. Use the player's selection when supplied."]
    for name in FILES:
        sections.extend(["## " + name, (SKILL / name).read_text(encoding="utf-8")])
    sections.extend(["## License", (ROOT / "LICENSE").read_text(encoding="utf-8")])
    (out / "PLAY.md").write_bytes("\n\n".join(sections).encode("utf-8"))


if __name__ == "__main__":
    build(ROOT / "dist")
