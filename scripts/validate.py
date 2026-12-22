"""Validasi struktur paket skill, lisensi, dan tautan internal."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/l10n-id"
errors = []


def check(condition, message):
    if not condition:
        errors.append(message)


skills = sorted((ROOT / "skills").rglob("SKILL.md"))
check(skills == [SKILL / "SKILL.md"], "Harus terdapat tepat satu skill: l10n-id.")
if not skills:
    raise SystemExit("Berkas SKILL.md tidak ditemukan.")

main = (SKILL / "SKILL.md").read_text(encoding="utf-8")
check(main.startswith("---\nname: l10n-id\n"), "Nama atau frontmatter skill tidak valid.")
check("license: CC-BY-4.0" in main, "Metadata lisensi skill tidak ditemukan.")
check((ROOT / "LICENSE").read_bytes() == (SKILL / "LICENSE").read_bytes(), "Salinan LICENSE berbeda.")

refs = set((SKILL / "references").rglob("*.md"))
linked = set()
docs = [ROOT / "README.md", SKILL / "SKILL.md", *sorted(refs)]
sumber_readme = ROOT / "sumber/README.md"
if sumber_readme.exists():
    docs.append(sumber_readme)

for doc in docs:
    content = doc.read_text(encoding="utf-8")
    for target in re.findall(r"\]\(([^)]+)\)", content):
        if target.startswith(("https://", "http://", "mailto:", "#")):
            continue
        path = (doc.parent / target.split("#", 1)[0]).resolve()
        check(path.exists(), f"{doc.relative_to(ROOT)}: tautan tidak ditemukan -> {target}")
        if doc == SKILL / "SKILL.md":
            linked.add(path)

unreachable = sorted(refs - linked)
check(
    not unreachable,
    "Referensi tidak tertaut dari SKILL.md: "
    + ", ".join(str(p.relative_to(SKILL)) for p in unreachable),
)

if errors:
    raise SystemExit("\n".join(errors))

print(f"OK: 1 skill, {len(refs)} referensi terjangkau, lisensi dan tautan valid.")
