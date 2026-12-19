"""Read-only local dashboard for the ModelTeX coordination repository."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import re
import subprocess
import threading
import time


def git(repo, *arguments, timeout=5):
    return subprocess.run(
        ['git', '-C', str(repo), *arguments],
        text=True, encoding='utf-8', errors='replace', capture_output=True,
        timeout=timeout, check=True,
        env={**os.environ, 'GIT_TERMINAL_PROMPT': '0', 'GCM_INTERACTIVE': 'Never'},
    ).stdout.strip()


def table(markdown, prefix, fields):
    rows = []
    for line in markdown.splitlines():
        cells = re.split(r'(?<!\\)\|', line)[1:-1]
        cells = [cell.strip().replace(r'\|', '|') for cell in cells]
        if len(cells) != len(fields) or not any(re.fullmatch(prefix + r'\d+', c) for c in cells[:2]):
            continue
        row = dict(zip(fields, cells))
        match = re.search(r'\[([^]]+)\]\(([^)]+)\)', row.get('repo', ''))
        if match and match.group(2).startswith('https://github.com/xexeo/'):
            row['url'] = match.group(2)
        for field, value in row.items():
            if field != 'url':
                row[field] = re.sub(r'\[([^]]+)\]\([^)]+\)', r'\1', value).replace('`', '')
        rows.append(row)
    return rows


def workspace_status(repo):
    try:
        status = git(repo, 'status', '--porcelain=v2', '--branch', '--untracked-files=normal')
        branch_match = re.search(r'^# branch\.head (.+)$', status, re.M)
        commit_match = re.search(r'^# branch\.oid ([0-9a-f]+)$', status, re.M)
        changes = sum(line and not line.startswith('#') for line in status.splitlines())
        branch = branch_match.group(1) if branch_match else 'HEAD destacado'
        commit = commit_match.group(1)[:7] if commit_match else 'sem commit'
        return {'name': repo.name, 'branch': branch, 'commit': commit, 'changes': changes}
    except (OSError, subprocess.SubprocessError):
        return {'name': repo.name, 'error': 'Leitura indisponível'}


class Dashboard:
    def __init__(self, root):
        self.root = root
        self.hub = next(p for p in root.iterdir() if p.name.casefold() == 'modeltex' and (p / '.git').exists())
        self.lock = threading.Lock()
        self.cached = None
        self.last_scan = float('-inf')
        self.last_fetch = float('-inf')
        self.fetch_ok = False
        self.refreshing = False

    def _refresh(self):
        try:
            current = time.monotonic()
            if current - self.last_fetch >= 60:
                self.last_fetch = current
                try:
                    git(self.hub, 'fetch', '--quiet', '--no-tags', 'origin', 'main', timeout=12)
                    self.fetch_ok = True
                except (OSError, subprocess.SubprocessError):
                    self.fetch_ok = False
            revision = git(self.hub, 'rev-parse', 'refs/remotes/origin/main')

            def published(path):
                return git(self.hub, 'show', f'{revision}:{path}')

            def locks():
                now = datetime.now(timezone.utc)
                paths = git(self.hub, 'ls-tree', '-r', '--name-only', revision, '--', 'locks/').splitlines()
                for path in paths:
                    if not path.endswith('.md') or path == 'locks/README.md':
                        continue
                    contents = published(path)
                    values = dict(re.findall(r'^- ([^:\n]+):\s*(.+)$', contents, re.M))
                    expires = values.get('Expira UTC', '')
                    try:
                        state = 'Expirado' if datetime.fromisoformat(expires.replace('Z', '+00:00')) <= now else 'Ativo'
                    except (ValueError, TypeError):
                        state = 'Expiração indefinida'
                    yield {'file': path, 'repo': values.get('Repositório', ''), 'agent': values.get('Agente e modelo', ''),
                           'scope': values.get('Escopo', ''), 'expires': expires, 'state': state}

            tasks = table(published('TODO.md'), 'MT-', ('id', 'repo', 'priority', 'state', 'agents', 'profile', 'review', 'next'))
            uml = table(published('uml/TODO.md'), 'UML-', ('order', 'id', 'name', 'state', 'agent', 'spec'))
            repos = sorted((p for p in self.root.iterdir() if p.name.casefold().startswith('modeltex') and (p / '.git').exists()),
                           key=lambda p: p.name.casefold())
            with ThreadPoolExecutor(max_workers=12) as pool:
                workspaces = list(pool.map(workspace_status, repos))
            snapshot = {'kind': 'modeltex-dashboard', 'revision': revision, 'task_rows': tasks, 'uml': uml,
                        'locks': list(locks()), 'repos': workspaces, 'online': self.fetch_ok,
                        'updated': datetime.now(timezone.utc).isoformat()}
            with self.lock:
                self.cached = snapshot
                self.last_scan = time.monotonic()
        finally:
            with self.lock:
                self.refreshing = False

    def snapshot(self):
        with self.lock:
            current = time.monotonic()
            stale = self.cached
            if (stale is None or current - self.last_scan >= 12) and not self.refreshing:
                self.refreshing = True
                threading.Thread(target=self._refresh, name='modeltex-dashboard-refresh', daemon=True).start()
            if stale is not None:
                return stale
        # Only the first request waits for initial data. Later refreshes use stale data.
        deadline = time.monotonic() + 20
        while time.monotonic() < deadline:
            with self.lock:
                if self.cached is not None:
                    return self.cached
                if not self.refreshing:
                    break
            time.sleep(0.05)
        raise subprocess.TimeoutExpired('ModelTeX dashboard initial refresh', 20)


def serve(root, port):
    dashboard = Dashboard(root)
    page = Path(__file__).with_name('painel.html').read_bytes()

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.headers.get('Host') != f'127.0.0.1:{port}':
                self.send_error(400)
                return
            try:
                if self.path == '/':
                    content, media = page, 'text/html; charset=utf-8'
                elif self.path == '/api/state':
                    content = json.dumps(dashboard.snapshot(), ensure_ascii=False).encode('utf-8')
                    media = 'application/json; charset=utf-8'
                else:
                    self.send_error(404)
                    return
            except (OSError, subprocess.SubprocessError):
                self.send_error(503, 'Leitura do ModelTeX indisponível')
                return
            self.send_response(200)
            self.send_header('Content-Type', media)
            self.send_header('Content-Length', str(len(content)))
            self.send_header('Cache-Control', 'no-store')
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.end_headers()
            self.wfile.write(content)

    with ThreadingHTTPServer(('127.0.0.1', port), Handler) as server:
        print(f'ModelTeX — http://127.0.0.1:{port}/', flush=True)
        server.serve_forever()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[2], help='Diretório GitHub com ModelTeX e seus pacotes')
    parser.add_argument('--port', type=int, default=8768)
    args = parser.parse_args()
    serve(args.root.resolve(), args.port)
