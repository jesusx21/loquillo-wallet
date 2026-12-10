import re
import subprocess
import sys
from importlib.metadata import version
from pathlib import Path


PACKAGE_PATTERN = re.compile(
    r'^(?P<name>[A-Za-z0-9][A-Za-z0-9._-]*)(?P<extras>\[[A-Za-z0-9._,-]+\])?$'
)
REQUIREMENT_NAME = re.compile(r'^\s*([A-Za-z0-9][A-Za-z0-9._-]*)')


def normalize_name(name: str) -> str:
    return re.sub(r'[-_.]+', '-', name).lower()


def add_requirement(path: Path, package: str, pip_command: list[str]) -> None:
    match = PACKAGE_PATTERN.fullmatch(package)

    if not match:
        raise ValueError('Use a package name with optional extras, for example fastapi[standard]')

    subprocess.run([*pip_command, 'install', package], check=True)
    name = match.group('name')
    requirement = f'{package}=={version(name)}'
    lines = path.read_text().splitlines()

    updated = []
    replaced = False

    for line in lines:
        existing = REQUIREMENT_NAME.match(line)

        if existing and normalize_name(existing.group(1)) == normalize_name(name):
            if not replaced:
                updated.append(requirement)
                replaced = True
        else:
            updated.append(line)
    if not replaced:
        updated.append(requirement)

    path.write_text('\n'.join(updated) + '\n')

    print(f'Registered {requirement} in {path}')


if __name__ == '__main__':
    if len(sys.argv) < 4:
        sys.exit('Usage: add_requirement.py REQUIREMENTS PACKAGE PIP_COMMAND [ARGS...]')

    try:
        add_requirement(Path(sys.argv[1]), sys.argv[2], sys.argv[3:])
    except (ValueError, subprocess.CalledProcessError) as error:
        sys.exit(str(error))
