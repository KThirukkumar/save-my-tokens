"""Build the portable skill from an explicit list of public files."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

root = Path(__file__).resolve().parent
name = "save-my-tokens"
entry = f"{name}/SKILL.md"
source = (root / "skills" / entry).read_bytes()
header = source.decode("utf-8").split("---", 2)
if len(header) != 3 or f"name: {name}" not in header[1].splitlines():
    raise ValueError("Check the skill name in SKILL.md")
licence = (root / "LICENSE").read_bytes()
(root / "skills" / name / "LICENSE").write_bytes(licence)
files = {entry: source, f"{name}/LICENSE": licence}
output = root / f"{name}.skill"
with ZipFile(output, "w") as package:
    for path, data in files.items():
        info = ZipInfo(path)
        info.external_attr = 0o100644 << 16
        package.writestr(info, data, compress_type=ZIP_DEFLATED)
with ZipFile(output) as package:
    if package.namelist() != list(files) or any(package.read(k) != v for k, v in files.items()):
        raise ValueError("Package differs from source")
print(f"Verified {output.name}")
