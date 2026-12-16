"""Assemble both offline distributions from the same reviewed sources."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/data-governance-lab"
SKILL = PLUGIN / "skills/run-lab"
FILES = ["SKILL.md", "references/contract.md", "references/studio.md", "references/dispatch.json"]


def build(out):
    out.mkdir(parents=True, exist_ok=True)
    with ZipFile(out / "data-governance-lab.zip", "w") as archive:
        for path in [PLUGIN / ".codex-plugin/plugin.json", *(SKILL / f for f in FILES)]:
            entry = ZipInfo(path.relative_to(PLUGIN).as_posix())
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, path.read_bytes(), compress_type=ZIP_DEFLATED)
    sections = ["# Play Data Governance Lab", "Use the following facilitator guide and inline resources. Start Last Dispatch unless the player requests another setup. Stop after the opening scene.\n"]
    for name in FILES:
        sections.extend(["## " + name, (SKILL / name).read_text(encoding="utf-8")])
    (out / "PLAY.md").write_text("\n\n".join(sections), encoding="utf-8")


if __name__ == "__main__":
    build(ROOT / "dist")
