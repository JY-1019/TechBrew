"""Build the uploadable skill and standalone task instructions from one source."""

from pathlib import Path
from zipfile import ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "techbrew"
DIST = ROOT / "dist"


def main():
    source = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    _, separator, body = source.partition("\n---\n")
    if not source.startswith("---\n") or not separator or not body.strip():
        raise ValueError("Expected YAML front matter followed by skill instructions")

    DIST.mkdir(exist_ok=True)
    (DIST / "techbrew.txt").write_text(body.lstrip(), encoding="utf-8")
    # Only ship the reviewed files. Fixed timestamps keep rebuilds reproducible.
    with ZipFile(DIST / "techbrew.zip", "w") as archive:
        for name, path in (
            ("SKILL.md", SKILL / "SKILL.md"),
            ("agents/openai.yaml", SKILL / "agents" / "openai.yaml"),
            ("LICENSE", ROOT / "LICENSE"),
        ):
            archive.writestr(ZipInfo(f"techbrew/{name}"), path.read_bytes())


if __name__ == "__main__":
    main()
