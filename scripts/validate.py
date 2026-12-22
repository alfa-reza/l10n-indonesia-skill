"""Validasi struktur paket skill, spesifikasi Agent Skills, lisensi, dan tautan internal."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/l10n-id"
errors = []


def check(condition, message):
    if not condition:
        errors.append(message)


def parse_frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not m:
        return {}
    data = {}
    for line in m.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        kv = re.match(r"^([a-zA-Z0-9_-]+):\s*(.*)$", line)
        if kv:
            val = kv.group(2).strip()
            if len(val) >= 2 and val[0] == val[-1] and val[0] in ("\"", "'"):
                val = val[1:-1]
            data[kv.group(1)] = val
    return data


skills = sorted((ROOT / "skills").rglob("SKILL.md"))
check(skills == [SKILL / "SKILL.md"], "Harus terdapat tepat satu skill: l10n-id.")
if not skills:
    raise SystemExit("Berkas SKILL.md tidak ditemukan.")

main = (SKILL / "SKILL.md").read_text(encoding="utf-8")
fm = parse_frontmatter(main)
name = fm.get("name", "")
desc = fm.get("description", "")
lic = fm.get("license", "")

check(name == SKILL.name, f"Frontmatter name harus cocok dengan folder ({SKILL.name}).")
check(bool(re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name)) and 1 <= len(name) <= 64, "Format atau panjang name tidak valid.")
check(1 <= len(desc) <= 1024 and "<" not in desc and ">" not in desc, "Description harus 1-1024 karakter dan bebas tag XML.")
check(lic == "CC-BY-4.0", "Metadata lisensi skill harus CC-BY-4.0.")
check(len(main.splitlines()) <= 500, "SKILL.md melebihi batas rekomendasi 500 baris.")
check((ROOT / "LICENSE").read_bytes() == (SKILL / "LICENSE").read_bytes(), "Salinan LICENSE berbeda.")

openai_yaml = SKILL / "agents/openai.yaml"
if openai_yaml.exists():
    oy = openai_yaml.read_text(encoding="utf-8")
    dn = re.search(r'^\s*display_name:\s*"([^"]+)"', oy, re.MULTILINE)
    sd = re.search(r'^\s*short_description:\s*"([^"]+)"', oy, re.MULTILINE)
    dp = re.search(r'^\s*default_prompt:\s*"([^"]+)"', oy, re.MULTILINE)
    check(bool(dn), "agents/openai.yaml: display_name tidak ditemukan.")
    check(bool(sd) and 25 <= len(sd.group(1)) <= 64, "agents/openai.yaml: short_description harus 25-64 karakter.")
    if dp:
        check("$l10n-id" in dp.group(1), "agents/openai.yaml: default_prompt harus menyebut $l10n-id.")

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
        if doc in refs and target.split("#", 1)[0].endswith(".md"):
            errors.append(f"{doc.relative_to(ROOT)}: hindari nested cross-link antar referensi -> {target}")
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

print(f"OK: 1 skill, {len(refs)} referensi terjangkau, spesifikasi Agent Skills, lisensi dan tautan valid.")
