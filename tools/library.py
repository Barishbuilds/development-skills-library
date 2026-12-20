#!/usr/bin/env python3
"""Browse, stage and install reviewed Agent Skills locally."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import shutil
import tempfile

ROOT = Path(__file__).resolve().parents[1]
NAME = re.compile(r'[a-z0-9]+(?:-[a-z0-9]+)*')
SHA256 = re.compile(r'[0-9a-f]{64}')
COMMIT = re.compile(r'[0-9a-f]{40}')
REPO = re.compile(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+')
CLIENT_ROOTS = {'codex': '.agents/skills', 'claude': '.claude/skills', 'cursor': '.cursor/skills'}
GROUPS = {
    'design': ('development-routing', 'interface-evidence', 'design-review'),
    'typography': ('better-layout', 'better-typography', 'better-colors', 'better-writing'),
    'backend': ('reliable-api-review', 'data-consistency-review'),
    'agent': ('development-routing', 'agent-feature-review'),
    'maintenance': ('skill-library-maintenance',),
    'planning': ('astra-task-brief', 'astra-spec-first', 'astra-wiki'),
    'review': ('astra-verify-done', 'astra-code-review', 'astra-refactor', 'astra-security'),
    'workflow': ('astra-ui', 'astra-motion', 'astra-subagents', 'astra-tune-instructions', 'astra-retro'),
}


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n', encoding='utf-8', newline='\n')


def safe_name(value):
    if not isinstance(value, str) or not NAME.fullmatch(value) or len(value) > 64:
        raise ValueError('Invalid Skill name')
    return value


def linked(path):
    return path.is_symlink() or getattr(path, 'is_junction', lambda: False)()


def canonical_destination(path):
    """Validate the supplied path before following a symlink or junction."""
    absolute = Path(path).expanduser().absolute()
    if any(linked(part) for part in (absolute, *absolute.parents)):
        raise ValueError('Destination or one of its parents is a link')
    return absolute.resolve()


def safe_relative(value):
    path = PurePosixPath(value)
    if (not path.parts or path.as_posix() != value or path.is_absolute() or '..' in path.parts or
            re.search(r'[\\:<>"|?*\x00-\x1f]', value)):
        raise ValueError(f'Unsafe package path: {value}')
    devices = {'con', 'prn', 'aux', 'nul', *(f'com{i}' for i in range(1, 10)),
               *(f'lpt{i}' for i in range(1, 10))}
    if any(part[-1] in ' .' or part.split('.')[0].lower() in devices for part in path.parts):
        raise ValueError(f'Nonportable package path: {value}')
    return path


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def tree_digest(files):
    serialized = json.dumps(files, sort_keys=True, separators=(',', ':'), ensure_ascii=False)
    return sha_bytes(serialized.encode('utf-8'))


def tree_files(directory):
    if not directory.is_dir() or linked(directory):
        raise ValueError(f'Package directory missing or linked: {directory}')
    files = {}
    names = set()
    for file in directory.rglob('*'):
        name = file.relative_to(directory).as_posix()
        safe_relative(name)
        if linked(file) or name.casefold() in names:
            raise ValueError(f'Linked file or case collision: {file}')
        names.add(name.casefold())
        if file.is_file():
            files[name] = sha_bytes(file.read_bytes())
        elif not file.is_dir():
            raise ValueError(f'Unsupported file type: {file}')
    if 'SKILL.md' not in files:
        raise ValueError(f'Missing SKILL.md in {directory}')
    return files


def package_registry(root=ROOT):
    rows = read_json(root / 'catalog/reviewed-packages.json')['packages']
    result = {safe_name(row['id']): row for row in rows}
    if len(result) != len(rows):
        raise ValueError('Duplicate reviewed package name')
    return result


def verified_bundle(root, package):
    source = root / 'skills' / safe_name(package['id'])
    if tree_files(source) != package['files']:
        raise ValueError(f'Bundle bytes differ from reviewed source: {package["id"]}')
    return source


def selection(packages, ids, groups):
    selected = dict.fromkeys(ids)
    for group in groups:
        selected.update(dict.fromkeys(GROUPS[group]))
    if not selected:
        raise ValueError('Choose one or more approved Skills or groups')
    if unknown := set(selected) - packages.keys():
        raise ValueError(f'Skills are not approved for installation: {", ".join(sorted(unknown))}')
    return list(selected)


def target_for(args):
    if args.dest is not None:
        return canonical_destination(args.dest)
    base = args.project if args.project is not None else Path.home()
    return canonical_destination(Path(base) / CLIENT_ROOTS[args.client])


def backup_package(source, expected, after, backup_dir):
    backup_dir.mkdir(parents=True, exist_ok=True)
    location = Path(tempfile.mkdtemp(prefix=f'{source.name}-', dir=backup_dir))
    stored = location / 'package'
    shutil.copytree(source, stored)
    if tree_digest(tree_files(stored)) != expected:
        raise ValueError('Backup failed hash verification')
    write_json(location / 'BACKUP.json', {
        'skill': source.name, 'tree_sha256': expected, 'expected_current_sha256': after,
        'created_utc': datetime.now(timezone.utc).isoformat(),
    })
    return location


def check_backup_dir(destination, backup_dir):
    if backup_dir == destination or backup_dir.is_relative_to(destination):
        raise ValueError('Keep rollback copies outside the active Skill directory')


def swap(source, target, old_digest, new_digest, backup_dir):
    """Verify bytes and replace one directory, retaining the former tree."""
    with tempfile.TemporaryDirectory(prefix='.skills-install-', dir=target.parent) as temp:
        work = Path(temp)
        pending = work / 'new'
        old = work / 'old'
        shutil.copytree(source, pending)
        if tree_digest(tree_files(pending)) != new_digest:
            raise ValueError('Copied package failed hash verification')
        if old_digest is None:
            if target.exists() or linked(target):
                raise FileExistsError(f'An existing package occupies {target.name}')
            pending.rename(target)
            return None
        if tree_digest(tree_files(target)) != old_digest:
            raise ValueError(f'{target.name} changed since the installation plan')
        backup = backup_package(target, old_digest, new_digest, backup_dir)
        target.rename(old)
        try:
            pending.rename(target)
        except BaseException:
            old.rename(target)
            raise
        return backup


def place(root, packages, selected, destination, backup_dir, dry_run=False, replace_tree=None):
    destination = canonical_destination(destination)
    backup_dir = canonical_destination(backup_dir)
    check_backup_dir(destination, backup_dir)
    if replace_tree and (len(selected) != 1 or not SHA256.fullmatch(replace_tree)):
        raise ValueError('Replacement requires one explicit Skill and the complete installed SHA-256 digest')
    plan = []
    checked_dependencies = set()
    for name in selected:
        package = packages[name]
        source = verified_bundle(root, package)
        for dependency in package.get('depends_on', []):
            if dependency in selected or dependency in checked_dependencies:
                continue
            if dependency not in packages or tree_files(destination / safe_name(dependency)) != packages[dependency]['files']:
                raise ValueError(f'{name} requires reviewed Skill {dependency}')
            checked_dependencies.add(dependency)
        for command in package.get('requires_commands', []):
            if not shutil.which(command):
                raise ValueError(f'Missing required executable for {name}: {command}')
        target = destination / name
        similar = [item for item in destination.iterdir() if item.name.casefold() == name.casefold()] if destination.is_dir() else []
        if any(item.name != name for item in similar):
            raise FileExistsError(f'Case-insensitive Skill name already in use: {name}')
        wanted = tree_digest(package['files'])
        existing = tree_digest(tree_files(target)) if similar else None
        if existing == wanted:
            state = 'already verified'
        elif existing and existing == replace_tree:
            state = 'replace with backup'
        elif existing:
            raise FileExistsError(f'Skill collision for {name}; found digest {existing}')
        elif replace_tree:
            raise ValueError(f'Cannot replace missing Skill {name}')
        else:
            state = 'install'
        plan.append((source, target, existing, wanted, state))

    for source, target, existing, wanted, state in plan:
        print(f'{state}: {target.name}  {wanted}')
        if dry_run or state == 'already verified':
            continue
        destination.mkdir(parents=True, exist_ok=True)
        backup = swap(source, target, existing, wanted, backup_dir)
        if backup:
            print(f'Rollback copy: {backup}')


def uninstall(packages, destination, name, backup_dir, dry_run):
    target = destination / name
    check_backup_dir(destination, backup_dir)
    expected = tree_digest(packages[name]['files'])
    if tree_digest(tree_files(target)) != expected:
        raise ValueError('Installed Skill changed; preserve it and inspect before uninstalling')
    if dry_run:
        print(f'Would remove verified package {name} from discovery after backup')
        return
    backup = backup_package(target, expected, None, backup_dir)
    # Remove from discovery after verifying the independent rollback copy.
    departed = destination.parent / 'skill-library-backups'
    departed = canonical_destination(departed)
    departed.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.skills-uninstall-', dir=departed) as temporary:
        target.rename(Path(temporary) / name)
    print(f'Removed {name} from discovery; rollback copy: {backup}')


def rollback(destination, backup, backup_dir, dry_run):
    check_backup_dir(destination, backup_dir)
    backup = canonical_destination(backup)
    receipt = read_json(backup / 'BACKUP.json')
    name = safe_name(receipt['skill'])
    target = destination / name
    source = backup / 'package'
    expected = receipt['expected_current_sha256']
    prior = receipt['tree_sha256']
    if not SHA256.fullmatch(prior) or tree_digest(tree_files(source)) != prior:
        raise ValueError('Rollback copy digest mismatch')
    current = tree_digest(tree_files(target)) if target.exists() or linked(target) else None
    if current != expected:
        raise ValueError('Current Skill differs from the rollback receipt')
    if not dry_run:
        destination.mkdir(parents=True, exist_ok=True)
        saved = swap(source, target, current, prior, backup_dir)
        if saved:
            print(f'Previous active tree preserved: {saved}')
    print(f'{"Would restore" if dry_run else "Restored"} {name}  {prior}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    browse = sub.add_parser('list', help='Browse the searchable catalog')
    browse.add_argument('query', nargs='?', default='')
    browse.add_argument('--status', choices=['active', 'reference-only', 'conditional', 'staged', 'rejected'])
    sub.add_parser('groups', help='Show selective installation groups')
    inspect = sub.add_parser('inspect', help='Print exact instructions and companion files')
    inspect.add_argument('skill')
    verify = sub.add_parser('verify', help='Compare installed packages with reviewed bundle hashes')
    verify.add_argument('skills', nargs='+')
    verify.add_argument('--dest', type=Path, required=True)
    for command in ('stage', 'install'):
        command_parser = sub.add_parser(command)
        command_parser.add_argument('skills', nargs='*')
        command_parser.add_argument('--group', choices=GROUPS, action='append', default=[])
        command_parser.add_argument('--dry-run', action='store_true')
        command_parser.add_argument('--dest', type=Path, required=command == 'stage')
        if command == 'install':
            command_parser.add_argument('--client', choices=CLIENT_ROOTS, default='codex')
            command_parser.add_argument('--project', type=Path)
            command_parser.add_argument('--backup-dir', type=Path)
            command_parser.add_argument('--replace-tree', metavar='EXACT_INSTALLED_SHA256')
    for command in ('uninstall', 'rollback'):
        command_parser = sub.add_parser(command)
        command_parser.add_argument('item')
        command_parser.add_argument('--dest', type=Path, required=True)
        command_parser.add_argument('--backup-dir', type=Path)
        command_parser.add_argument('--dry-run', action='store_true')

    args = parser.parse_args()
    try:
        packages = package_registry()
        if args.command == 'list':
            from discovery import search_discovery
            index = read_json(ROOT / 'SKILLS_MANIFEST.json')['skills']
            for row in search_discovery(index, args.query, args.status):
                state = row['installation']['status']
                instruction = row['instruction']
                print(f"{state:14} {row['name']:35} {instruction['url'] or instruction['path']}")
        elif args.command == 'groups':
            for group, names in GROUPS.items():
                print(f'{group}: {", ".join(names)}')
        elif args.command == 'inspect':
            if args.skill not in packages:
                raise ValueError('This Skill is outside the bundled release; consult catalog/skills.json')
            package = packages[args.skill]
            source = verified_bundle(ROOT, package)
            print(f'{args.skill} | {package["license"]} | {tree_digest(package["files"])}')
            print('Package files: ' + ', '.join(sorted(package['files'])))
            print((source / 'SKILL.md').read_text(encoding='utf-8'))
        elif args.command == 'verify':
            destination = canonical_destination(args.dest)
            for name in selection(packages, args.skills, []):
                package = packages[name]
                verified_bundle(ROOT, package)
                if tree_files(destination / name) != package['files']:
                    raise ValueError(f'Installed Skill differs from the reviewed bundle: {name}')
                print(f'verified: {name}  {tree_digest(package["files"])}')
        else:
            dest = target_for(args)
            if dest == ROOT or dest.is_relative_to(ROOT / 'skills') or dest.is_relative_to(ROOT / 'catalog'):
                raise ValueError('Choose a destination outside the distribution source folders')
            backup = canonical_destination(getattr(args, 'backup_dir', None) or dest.parent / 'skill-library-backups')
            if args.command in {'stage', 'install'}:
                selected = selection(packages, args.skills, args.group)
                place(ROOT, packages, selected, dest, backup, args.dry_run, getattr(args, 'replace_tree', None))
            elif args.command == 'uninstall':
                if args.item not in packages:
                    raise ValueError('Skill is outside this release')
                uninstall(packages, dest, args.item, backup, args.dry_run)
            else:
                rollback(dest, Path(args.item), backup, args.dry_run)
    except (OSError, ValueError) as error:
        parser.exit(1, f'{error}\n')


if __name__ == '__main__':
    main()
