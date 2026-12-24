#!/usr/bin/env python3
"""Build portable, reproducible skill ZIPs for GitHub Pages (standard library only)."""
from io import BytesIO
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parent
SKILLS = ('generate-atdd', 'generate-bdd', 'generate-tdd')
# Ship only the public resources belonging to each skill, never hidden local files.
RESOURCES = ('SKILL.md', 'agents/openai.yaml', 'references/semantic-rules.md',
             'references/writing-examples.md', 'assets/output-template.md')


def skill_files(name):
    folder = ROOT / 'skills' / name
    if folder.is_symlink():
        raise ValueError(f'Symlink not allowed in a skill package: {folder}')
    result = []
    for relative in RESOURCES:
        path = folder / relative
        if not path.is_file():
            raise ValueError(f'Missing skill resource: {path}')
        if path.is_symlink() or folder.resolve() not in path.resolve().parents:
            raise ValueError(f'Resource escapes the skill folder: {path}')
        result.append((f'{name}/{relative}', path.read_bytes()))
    return result


def archive(files):
    stream = BytesIO()
    with ZipFile(stream, 'w', compression=ZIP_DEFLATED, compresslevel=9) as package:
        for name, data in sorted(files):
            info = ZipInfo(name, date_time=(2026, 12, 22, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            info.compress_type = ZIP_DEFLATED
            package.writestr(info, data)
    return stream.getvalue()


def build_packages():
    # Read every input first; an incomplete skill must not publish partial packages.
    sources = {name: skill_files(name) for name in SKILLS}
    output = ROOT / 'downloads'
    output.mkdir(exist_ok=True)
    packages = {f'{name}.zip': archive(files) for name, files in sources.items()}
    packages['semantic-case-skills.zip'] = archive([
        entry for files in sources.values() for entry in files
    ])
    for name, data in packages.items():
        (output / name).write_bytes(data)
    return list(packages)


if __name__ == '__main__':
    for filename in build_packages():
        print('Built develop/downloads/' + filename)
