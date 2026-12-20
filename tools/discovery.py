"""Generate agent discovery files from reviewed package and upstream records."""
import csv
import io
import json
import re
from urllib.parse import quote

from library import COMMIT, read_json, safe_relative

OUTPUTS = {'MASTER_SKILLS_CATALOG.md', 'SKILLS_MANIFEST.json', 'SKILLS_MANIFEST.csv', 'LIBRARY_VERSION.json'}
STOP_WORDS = {'a', 'an', 'and', 'for', 'in', 'of', 'the', 'to', 'with'}


def search_discovery(rows, query, status=None):
    query = query.casefold().strip()
    terms = set(re.findall(r'[a-z0-9]+', query)) - STOP_WORDS
    ranked = []
    for row in rows:
        if status and row['installation']['status'] != status:
            continue
        title = row['name'].casefold()
        triggers = ' '.join(row['task_triggers']).casefold()
        topics = ' '.join((triggers, row['source']['repository'] or '',
                          *row['disciplines'], *row['keywords'],
                          *row['frameworks_and_platforms'], row['description'])).casefold()
        matches = sum(3 if term in title.split('-') else
                      2 if re.search(rf'\b{term}\b', triggers) else
                      1 if re.search(rf'\b{term}\b', topics) else 0 for term in terms)
        exact = bool(query and (query == title or query in triggers))
        if not terms or matches or exact:
            ranked.append((matches + (5 if exact else 0), row))
    ranked.sort(key=lambda item: (-item[0], not item[1]['installation']['available'], item[1]['id']))
    return [row for _, row in ranked]


def as_json(value):
    return json.dumps(value, indent=2, ensure_ascii=False) + '\n'


def raw_upstream(repo, commit, file):
    return f'https://raw.githubusercontent.com/{repo}/{commit}/{quote(file, safe="/.-_")}'


def build_discovery(root, index, packages):
    notes = read_json(root / 'catalog/discovery-notes.json')
    release = notes['approved_release']
    if not COMMIT.fullmatch(release['commit']) or release['tag'] != 'v' + release['version']:
        raise ValueError('Invalid approved-release provenance')
    verified_at = release['validation']
    checkout_version = index['version']
    declared_upstream = set()
    rows = []
    for entry in index['entries']:
        name = entry['name']
        repo = entry.get('repository')
        commit = entry.get('source_commit')
        path = entry.get('source_path')
        locator = f'{repo}|{path}' if repo else None
        installed = entry['installable']
        bundle = packages.get(name) if installed else None
        relevance = notes['upstream'].get(locator, {})
        if relevance:
            declared_upstream.add(locator)
        source = {'repository': repo or release['repository'], 'commit': commit, 'source_path': path,
                  'url': entry.get('url')}
        verification = {'package': 'not bundled', 'runtime': 'not verified for this distribution'}
        if installed:
            applicability, intent, companions = notes['packages'][name]
            instructions = {'path': entry['entry'], 'url': None}
            resources = [{'path': f'skills/{name}/{file}', 'url': None}
                         for file in sorted(bundle['files']) if file not in {'SKILL.md', 'LICENSE'}]
            if not repo:
                source.update(source_path=entry['entry'])
            review = 'approved distribution; verification is scoped to files, installer and available clients'
            verification = {'package': 'complete reviewed text package with SHA-256 and license record',
                            'runtime': 'installer exercised on Windows, Linux and macOS in v0.2.0',
                            'client': 'Windows Codex checked with two representative v0.1.0 packages; Antigravity live discovery verified for the 12 bundled Astra packages'}
            row = {
                'id': f'bundle:{name}', 'name': name, 'description': entry['description'],
                'disciplines': entry['tags'], 'task_triggers': [intent], 'keywords': entry['tags'],
                'instruction': instructions, 'resources': resources,
                'frameworks_and_platforms': [applicability],
                'installation': {'available': True, 'status': entry['status']},
                'dependencies': bundle.get('depends_on', []),
                'prerequisites': ['Python 3.10+ for the supplied installer, or copy into a compatible Agent Skills directory.'],
                'license': {'spdx': bundle['license'], 'record': bundle['license_path']},
                'review': review, 'verification': verification,
                'complementary_skills': companions,
                'limitations': ['Client discovery outside the verified Windows Codex example remains unverified.'],
            }
        else:
            prefix = path.removesuffix('SKILL.md')
            resources = []
            for file in relevance.get('companions', []):
                full_path = prefix + safe_relative(file).as_posix()
                resources.append({'path': full_path, 'url': raw_upstream(repo, commit, full_path)})
            row = {
                'id': f'{repo.casefold()}:{path}', 'name': name,
                'description': relevance.get('description', f'Pinned upstream instructions for {name}.'),
                'disciplines': relevance.get('disciplines', []),
                'task_triggers': relevance.get('task_triggers', []),
                'keywords': list(dict.fromkeys([name, *name.split('-'), *relevance.get('task_triggers', [])])),
                'instruction': {'path': path, 'url': raw_upstream(repo, commit, path)},
                'resources': resources, 'frameworks_and_platforms': relevance.get('frameworks', []),
                'installation': {'available': False, 'status': entry['status']},
                'dependencies': [],
                'prerequisites': relevance.get('prerequisites', [entry.get('requirements', 'Check the pinned instructions and upstream prerequisites.')]),
                'license': {'spdx': None, 'record': 'Check the exact upstream license and resource rights.'},
                'review': 'upstream index and pinned reference only',
                'verification': verification, 'complementary_skills': relevance.get('complementary_skills', []),
                'limitations': ['Package content and runtime are outside this distribution. Unlisted companions and license details require upstream review.'],
            }
            if entry.get('candidate_commit'):
                row['staged_candidate_commit'] = entry['candidate_commit']
        row['source'] = source
        if any(skill not in packages for skill in row['complementary_skills']):
            raise ValueError(f'Unknown complementary Skill for {name}')
        rows.append(row)
    if declared_upstream != set(notes['upstream']) or set(notes['packages']) != set(packages):
        raise ValueError('Stale or incomplete discovery notes')
    if len({row['id'] for row in rows}) != len(rows):
        raise ValueError('Duplicate discovery identifier')
    counts = {'distributed': len(packages), 'upstream_entries': index['upstream_entries'],
              'upstream_repositories': index['upstream_repositories']}
    version = {'checkout_version': checkout_version, 'approved_public_release': release,
               'checkout_status': 'local candidate' if checkout_version != release['version'] else 'approved version',
               'inventory': counts,
               'provenance': 'Package files are listed in catalog/reviewed-packages.json; upstream pins are in catalog/upstream-lock.json.'}
    manifest = {'schema': 1, 'version': checkout_version, 'approved_public_release': release['version'],
                'inventory': counts,
                'metadata_notes': 'Null or empty upstream metadata means this library has not verified it; consult the pinned upstream instruction.',
                'skills': rows}
    f = io.StringIO(newline='')
    fields = ['id','name','description','disciplines','task_triggers','keywords','source_repository','source_commit',
              'instruction_path','instruction_url','companion_paths','companion_urls','frameworks_and_platforms',
              'installable','status','dependencies','prerequisites','license','review','verification','complementary_skills','limitations']
    writer = csv.DictWriter(f, fields, lineterminator='\n')
    writer.writeheader()
    for item in rows:
        values = {key: item[key] for key in ('id','name','description','review')}
        for key in ('disciplines','task_triggers','keywords','frameworks_and_platforms','dependencies',
                    'prerequisites','complementary_skills','limitations'):
            values[key] = ' | '.join(item[key])
        values.update(source_repository=item['source']['repository'],source_commit=item['source']['commit'],
                      instruction_path=item['instruction']['path'],instruction_url=item['instruction']['url'],
                      companion_paths=' | '.join(resource['path'] for resource in item['resources']),
                      companion_urls=' | '.join(resource['url'] or '' for resource in item['resources']),
                      installable=item['installation']['available'],status=item['installation']['status'],
                      license=item['license']['spdx'],verification=json.dumps(item['verification'],sort_keys=True))
        writer.writerow(values)
    catalog = ['# Master Skills catalog', '',
               f"{counts['distributed']} installable packages and {counts['upstream_entries']} pinned upstream entries across {counts['upstream_repositories']} repositories.",
               '', '[Task routes](SKILL_ROUTING.md) · [Structured inventory](SKILLS_MANIFEST.json) · [CSV](SKILLS_MANIFEST.csv)', '',
               'Select a task and open the exact instruction link. The manifest lists companion files, prerequisites and verification scope. Upstream entries are outside the installable distribution unless marked active.',
               '', '| Skill | Status | Topics |', '| --- | --- | --- |']
    for item in rows:
        target = item['instruction']['url'] or item['instruction']['path']
        name = item['name'].replace('|','/')
        tags = ', '.join(item['disciplines']) or ', '.join(item['keywords'][:3])
        catalog.append(f"| [{name}]({target}) | {item['installation']['status']} | {tags} |")
    return {'MASTER_SKILLS_CATALOG.md':'\n'.join(catalog)+'\n','SKILLS_MANIFEST.json':as_json(manifest),
            'SKILLS_MANIFEST.csv':f.getvalue(),'LIBRARY_VERSION.json':as_json(version)}
