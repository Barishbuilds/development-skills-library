#!/usr/bin/env python3
"""Verify the publishable tree and generate data from its reviewed file list."""
import argparse
from collections import Counter
import csv
import io
import json
import re
from urllib.parse import quote, unquote, urlsplit

from library import (COMMIT, REPO, ROOT, SHA256, linked, package_registry, read_json,
                     safe_relative, tree_digest, verified_bundle)
from discovery import OUTPUTS, build_discovery

TOP = {'README.md', 'LICENSE', 'VERSION', 'CONTRIBUTING.md', 'SECURITY.md', 'CHANGELOG.md',
       'THIRD_PARTY_NOTICES.md', 'NOW_PROJECT_SKILL_ROUTER.md', '.gitignore', '.gitattributes',
       '.github/workflows/validate.yml', 'AGENTS.md', 'llms.txt', 'SKILL_ROUTING.md'} | OUTPUTS
CATALOG = {'reviewed-packages.json', 'upstream-sources.json', 'upstream-lock.json',
           'skills.json', 'skills.csv', 'license-manifest.json', 'CATALOG.md', 'discovery-notes.json'}
DOCS = {'agents.md', 'routing.md', 'reference-notes.md', 'mcp.md', 'websites.md',
        'maintenance.md', 'project-fallback.md'}
TOOLS = {'library.py', 'upstream.py', 'validate_release.py', 'discovery.py'}
TESTS = {'test_library.py', 'test_upstream.py', 'test_validation.py', 'test_discovery.py'}
STATUSES = {'active', 'reference-only', 'conditional', 'staged', 'rejected'}
VERSION = re.compile(r'[0-9]+\.[0-9]+\.[0-9]+')
SENSITIVE = {
    'private host path': re.compile(r'(?i)(?:[a-z]:[\\/][a-z0-9_. -]+[\\/]|/(?:Users|home)/[a-z0-9_.-]+/)'),
    'private credentials': re.compile(
        r'-----BEGIN (?:[A-Z ]+ )?PRIVATE KEY-----|\b(?:gh[pousr]_[A-Za-z0-9_]{20,}|'
        r'github_pat_[A-Za-z0-9_]{20,}|sk-(?:proj-|svcacct-)?[A-Za-z0-9_-]{24,}|'
        r'AKIA[0-9A-Z]{16}|xox[baprs]-[A-Za-z0-9-]{12,}|AIza[A-Za-z0-9_-]{30,})'),
    'credentials in URL': re.compile(r'https?://[^/\s]+:[^/\s]+@'),
    'local deployment artifact': re.compile(r'(?i)\.(?:apk|aab|pfx|jks|keystore)(?=[\s"\x60<>)])'),
}


def safe_repo(value):
    if not isinstance(value, str) or not REPO.fullmatch(value) or set(value.split('/')) & {'.', '..'}:
        raise ValueError('Invalid public source repository')
    return value


def render_json(value):
    return json.dumps(value, indent=2, ensure_ascii=False) + '\n'


def read_sources(root):
    entries = read_json(root / 'catalog/upstream-sources.json')['entries']
    registry = read_json(root / 'catalog/upstream-lock.json')['repositories']
    repository_names = {}
    for row in registry:
        name = safe_repo(row['repo']).casefold()
        if name in repository_names or (row['baseline'] and not COMMIT.fullmatch(row['baseline'])):
            raise ValueError(f'Duplicate repo or invalid baseline: {name}')
        repository_names[name] = row
    keys = set()
    for row in entries:
        repo = safe_repo(row['repository'])
        path = safe_relative(row['source_path'])
        revision = row['source_commit']
        key = (repo.casefold(), path.as_posix())
        if key in keys or repo.casefold() not in repository_names:
            raise ValueError(f'Duplicate or unmonitored source: {key}')
        keys.add(key)
        expected_url = f'https://github.com/{repo}/blob/{revision}/{quote(path.as_posix(), safe="/.-_")}'
        if row['status'] not in STATUSES or not COMMIT.fullmatch(revision) or row['url'] != expected_url:
            raise ValueError(f'Invalid Skill source record: {key}')
        if row['status'] == 'conditional' and not row.get('requirements'):
            raise ValueError(f'Missing usage prerequisites: {key}')
        if row['status'] == 'staged' and not COMMIT.fullmatch(row.get('candidate_commit', '')):
            raise ValueError(f'Missing candidate pin: {key}')
    return entries, registry


def catalog_outputs(root):
    packages = package_registry(root)
    sources, repos = read_sources(root)
    version = (root / 'VERSION').read_text(encoding='utf-8').strip()
    if not VERSION.fullmatch(version):
        raise ValueError('Invalid release version')
    location = {row['package']: row for row in sources if row.get('package')}
    if len(location) != sum('package' in row for row in sources):
        raise ValueError('Duplicate source records for a bundled package')
    entries = [{**row, 'installable': False} for row in sources if 'package' not in row]
    licensing = []
    attribution_lines = []
    bundled_ids = set()
    for name, row in packages.items():
        source = verified_bundle(root, row)
        files = row['files']
        origin = row['source']
        if any(not SHA256.fullmatch(digest) for digest in files.values()):
            raise ValueError(f'Invalid checksum in {name}')
        expected_license_path = f'skills/{name}/LICENSE'
        notice = (source / 'LICENSE').read_text(encoding='utf-8')
        if row['license_path'] != expected_license_path or row['license'] != 'MIT' or 'MIT License' not in notice:
            raise ValueError(f'Unsupported or missing license for {name}')
        if origin['copyright'] not in notice or not origin.get('notes'):
            raise ValueError(f'Missing attribution for {name}')
        doc = (source / 'SKILL.md').read_text(encoding='utf-8')
        sections = doc.split('---', 2)
        if len(sections) != 3 or sections[0] or not re.search(rf'^name: {re.escape(name)}$', sections[1], re.M):
            raise ValueError(f'Invalid Skill front matter: {name}')
        declared = re.search(r'^description: (.+)$', sections[1], re.M)
        if not declared or not 1 <= len(declared.group(1).strip()) <= 1024 or not sections[2].strip():
            raise ValueError(f'Invalid Skill description or empty instructions: {name}')
        if not set(row.get('depends_on', [])) <= packages.keys():
            raise ValueError(f'Unbundled dependency for {name}')
        record = {'name': name, 'status': 'active', 'installable': True,
                  'entry': f'skills/{name}/SKILL.md', 'description': row['description'],
                  'tags': row['tags'], 'tree_sha256': tree_digest(files), 'license': row['license']}
        if 'repo' in origin:
            upstream = location.get(name)
            if not upstream or (upstream['repository'], upstream['source_commit'], upstream['source_path'], upstream['status']) != (
                    origin['repo'], origin['commit'], origin['entry'], 'active'):
                raise ValueError(f'Published source pin mismatch: {name}')
            bundled_ids.add(name)
            record.update(repository=origin['repo'], source_commit=origin['commit'],
                          source_path=origin['entry'], url=upstream['url'])
            attribution_lines.append(
                f'- **{name}** · {origin["copyright"]}. {origin["notes"]} '
                f'[Pinned source]({upstream["url"]}) · [MIT notice]({expected_license_path}).')
        licensing.append({'package': name, 'spdx': row['license'],
                          'license_path': expected_license_path, 'notice_sha256': files['LICENSE'],
                          'provenance': origin, 'files': [
                              {'path': f'skills/{name}/{path}', 'sha256': digest, 'spdx': row['license']}
                              for path, digest in sorted(files.items())
                          ]})
        entries.append(record)
    if bundled_ids != location.keys() or any(row['status'] == 'active' for row in entries if not row['installable']):
        raise ValueError('The active category must consist only of reviewed bundles')
    entries.sort(key=lambda item: (not item['installable'], item['name'], item.get('repository', '')))
    index = {'version': version, 'upstream_repositories': len(repos), 'upstream_entries': len(sources),
             'bundled': len(packages), 'entries': entries}
    csv_buffer = io.StringIO(newline='')
    fields = ['name', 'status', 'installable', 'repository', 'source_commit', 'source_path', 'url', 'entry', 'tags', 'requirements']
    csv_writer = csv.DictWriter(csv_buffer, fields, extrasaction='ignore', lineterminator='\n')
    csv_writer.writeheader()
    for entry in entries:
        csv_writer.writerow({**entry, 'tags': ' '.join(entry.get('tags', []))})
    counts = Counter(row['status'] for row in entries)
    catalog_lines = ['# Skills catalog', '',
                     f'Release {version} · {len(packages)} installable packages · {len(sources)} upstream entries across {len(repos)} repositories.',
                     '', '| Status | Count | Meaning |', '| --- | ---: | --- |',
                     f'| active | {counts["active"]} | Reviewed package included in this release |',
                     f'| reference-only | {counts["reference-only"]} | Pinned upstream documentation for selective research |',
                     f'| conditional | {counts["conditional"]} | Upstream source requires setup, access or runtime review |',
                     f'| staged | {counts["staged"]} | Candidate tracked for additional review |',
                     f'| rejected | {counts["rejected"]} | Evaluated and excluded from installation |',
                     '', '[Searchable JSON](skills.json) · [CSV](skills.csv) · [Original guidance for using references](../docs/reference-notes.md)',
                     '', '## Installable packages', '', '| Skill | Topics | Use |', '| --- | --- | --- |']
    for entry in entries:
        if entry['installable']:
            catalog_lines.append(
                f'| [{entry["name"]}](../{entry["entry"]}) | {", ".join(entry["tags"])} | {entry["description"]} |')
    catalog_lines.extend(['', '## Pinned upstream source index', '',
                          'These entries point to original public sources. A listing does not grant redistribution or approval to run the package.', '',
                          '| Skill | Source | Disposition |', '| --- | --- | --- |'])
    for entry in entries:
        if not entry['installable']:
            display = entry['name'].replace('|', '/')
            catalog_lines.append(f'| [{display}]({entry["url"]}) | {entry["repository"]} | {entry["status"]} |')
    notices = ['# Third-party notices', '',
               'This project licenses its original tooling and authored material under the [MIT license](LICENSE). '
               'Bundled third-party instructions, text and metadata retain their upstream notices.',
               '', '## Bundled third-party material', '', *attribution_lines, '',
               'The [licensing manifest](catalog/license-manifest.json) records the notice and file SHA-256 for each bundled file. '
               'Catalog-only entries link to external upstream work. Their code, media and documentation remain subject to upstream terms.', '']
    return {
        'catalog/skills.json': render_json(index),
        'catalog/skills.csv': csv_buffer.getvalue(),
        'catalog/license-manifest.json': render_json({'version': version, 'packages': licensing}),
        'catalog/CATALOG.md': '\n'.join(catalog_lines) + '\n',
        'THIRD_PARTY_NOTICES.md': '\n'.join(notices),
        **build_discovery(root, index, packages),
    }


def expected_paths(root):
    paths = TOP | {f'catalog/{name}' for name in CATALOG} | {f'docs/{name}' for name in DOCS}
    paths |= {f'tools/{name}' for name in TOOLS} | {f'tests/{name}' for name in TESTS}
    for name, package in package_registry(root).items():
        paths |= {f'skills/{name}/{path}' for path in package['files']}
    return paths


def disclosure_signals(path, data):
    if len(data) > 2 * 1024 * 1024 or b'\0' in data:
        return ['over limit or binary']
    try:
        content = data.decode('utf-8')
    except UnicodeDecodeError:
        return ['non-UTF-8 content']
    return [label for label, pattern in SENSITIVE.items() if pattern.search(content)]


def verify_files(root):
    expected = expected_paths(root)
    discovered = set()
    casefold = set()
    for path in root.rglob('*'):
        rel = path.relative_to(root)
        if rel.parts[0] == '.git' or '__pycache__' in rel.parts:
            continue
        if linked(path):
            raise ValueError(f'Linked publication item: {rel}')
        if path.is_file():
            name = rel.as_posix()
            if name.casefold() in casefold:
                raise ValueError(f'Case collision: {name}')
            casefold.add(name.casefold())
            discovered.add(name)
    if discovered != expected:
        surplus = ', '.join(sorted(discovered - expected))
        missing = ', '.join(sorted(expected - discovered))
        raise ValueError(f'Unexpected publication files [{surplus}]; missing [{missing}]')
    for name in sorted(expected):
        path = root / name
        found = disclosure_signals(name, path.read_bytes())
        if found:
            raise ValueError(f'{name}: {", ".join(found)}')
        if path.suffix.lower() == '.md' or name == 'llms.txt':
            strings = path.read_text(encoding='utf-8')
            for target in re.findall(r'\]\(([^)\n]+)\)', strings):
                link = target.strip('<>')
                parsed = urlsplit(link)
                if parsed.scheme or parsed.netloc or not parsed.path:
                    continue
                destination = (path.parent / unquote(parsed.path)).resolve()
                if not destination.is_relative_to(root.resolve()) or not destination.exists():
                    raise ValueError(f'Broken internal reference in {name}: {link}')
    return len(expected)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='Regenerate indexes from manually reviewed inputs')
    args = parser.parse_args()
    try:
        for name, content in catalog_outputs(ROOT).items():
            path = ROOT / name
            if args.write:
                path.write_text(content, encoding='utf-8', newline='\n')
            elif path.read_text(encoding='utf-8') != content:
                raise ValueError(f'Generated content stale: {name}; run validation with --write')
        count = verify_files(ROOT)
        print(f'Validated {count} publishable files, package hashes, per-file licensing and internal links')
    except (OSError, ValueError) as error:
        parser.exit(1, f'{error}\n')


if __name__ == '__main__':
    main()
