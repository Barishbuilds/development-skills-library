#!/usr/bin/env python3
"""Check public GitHub repository metadata and print a proposal for review."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import json
import os
import shutil
import subprocess
import tempfile

from library import COMMIT, ROOT, read_json
from validate_release import safe_repo


def public_head(repository):
    name = safe_repo(repository)
    git = shutil.which('git')
    if git is None:
        raise ValueError('Git is required for upstream checks')
    environment = {key: value for key, value in os.environ.items()
                   if not key.upper().startswith('GIT_')}
    environment.update(GIT_TERMINAL_PROMPT='0', GIT_CONFIG_NOSYSTEM='1', GIT_CONFIG_GLOBAL=os.devnull)
    command = [git, '-c', 'credential.helper=', '-c', 'http.sslVerify=true',
               '-c', 'http.followRedirects=false', '-c', 'protocol.allow=never',
               '-c', 'protocol.https.allow=always', 'ls-remote', '--symref', '--exit-code',
               f'https://github.com/{name}.git', 'HEAD']
    with tempfile.TemporaryDirectory(prefix='skill-upstream-') as work:
        result = subprocess.run(command, cwd=work, env=environment, capture_output=True,
                                text=True, encoding='utf-8', timeout=20, check=False)
    if result.returncode:
        raise ValueError('Public repository or TLS/network lookup unavailable')
    heads = []
    branches = []
    for line in result.stdout.splitlines():
        value, _, ref = line.partition('\t')
        if ref != 'HEAD':
            continue
        if COMMIT.fullmatch(value):
            heads.append(value)
        elif value.startswith('ref: refs/heads/'):
            branches.append(value.removeprefix('ref: refs/heads/'))
    if len(heads) != 1 or len(branches) != 1:
        raise ValueError('Unexpected public HEAD response')
    return heads[0], branches[0]


def candidate_report(registry, head_lookup=public_head):
    def check(row):
        name = safe_repo(row['repo'])
        pinned = row['baseline']
        if pinned and not COMMIT.fullmatch(pinned):
            raise ValueError('Invalid approved baseline')
        base = {'repo': name, 'baseline': pinned}
        try:
            observed, branch = head_lookup(name)
            if not COMMIT.fullmatch(observed):
                raise ValueError('Invalid observed commit')
        except (OSError, ValueError, subprocess.TimeoutExpired) as error:
            return {**base, 'state': 'unavailable', 'failure': type(error).__name__}
        state = 'same' if observed == pinned else 'changed' if pinned else 'newly reachable'
        details = {**base, 'state': state, 'observed_commit': observed, 'branch': branch}
        if state != 'same':
            details['review'] = f'https://github.com/{name}/tree/{observed}'
            if pinned:
                details['compare'] = f'https://github.com/{name}/compare/{pinned}...{observed}'
        return details

    with ThreadPoolExecutor(max_workers=4) as pool:
        outcomes = list(pool.map(check, registry))
    return {'checked_utc': datetime.now(timezone.utc).isoformat(),
            'scope': 'Public HEAD metadata only; changes require file, licensing and dependency review.',
            'repositories': outcomes}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', action='append', help='Limit checks to named monitored repositories')
    args = parser.parse_args()
    try:
        rows = read_json(ROOT / 'catalog/upstream-lock.json')['repositories']
        if args.repo:
            requested = {safe_repo(name).casefold() for name in args.repo}
            rows = [row for row in rows if row['repo'].casefold() in requested]
            if len(rows) != len(requested):
                raise ValueError('Requested repository is outside the monitored registry')
        print(json.dumps(candidate_report(rows), indent=2))
    except (OSError, ValueError) as error:
        parser.exit(1, f'{error}\n')


if __name__ == '__main__':
    main()
