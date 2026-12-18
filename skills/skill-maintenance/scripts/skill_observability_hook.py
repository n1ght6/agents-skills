"""Opt-in local Codex hook. Exit quietly on absent, unsupported or failed input."""
import argparse
import datetime as dt
import json
import importlib.util
import os
import sys
import time
from pathlib import Path

try:
    sibling = Path(__file__).with_name('skill_observability.py')
    module_spec = importlib.util.spec_from_file_location('skill_observability', sibling)
    obs = importlib.util.module_from_spec(module_spec)
    module_spec.loader.exec_module(obs)
except Exception:
    obs = None


def signals(payload, key, catalog):
    phase = payload.get('hook_event_name')
    if phase != 'PreToolUse' or payload.get('tool_name') != 'Bash':
        return
    session, turn, call = (obs.ident(payload.get(k)) for k in ('session_id', 'turn_id', 'tool_use_id'))
    if not all((session, turn, call)):
        return
    args = payload.get('tool_input')
    if not isinstance(args, dict):
        return
    now = dt.datetime.now(dt.timezone.utc).isoformat()
    for skill, kind in obs.call_targets('exec_command', args, payload.get('cwd'), catalog, live=True):
        yield obs.make_event(key, kind, skill, session, turn, call, 'hook', now)


def append_locked(fd, data):
    if os.name == 'nt':
        import msvcrt

        def lock(acquire):
            os.lseek(fd, 0, os.SEEK_SET)
            msvcrt.locking(fd, msvcrt.LK_NBLCK if acquire else msvcrt.LK_UNLCK, 1)
    else:
        import fcntl

        def lock(acquire):
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB if acquire else fcntl.LOCK_UN)

    deadline = time.monotonic() + 0.15
    while True:
        try:
            lock(True)
            break
        except OSError:
            if time.monotonic() >= deadline:
                return
            time.sleep(0.005)
    try:
        remainder = memoryview(data)
        while remainder:
            written = os.write(fd, remainder)
            if not written:
                break
            remainder = remainder[written:]
    finally:
        lock(False)


def main():
    if obs is None:
        return
    parser = argparse.ArgumentParser(exit_on_error=False)
    parser.add_argument('--codex-home', required=True, type=Path)
    parser.add_argument('--skills-root', required=True, type=Path)
    parser.add_argument('--project-skills-root', action='append', type=obs.project_root, default=[])
    try:
        args = parser.parse_args()
        raw = sys.stdin.buffer.read(obs.MAX_LINE + 1)
        if len(raw) > obs.MAX_LINE:
            return
        payload = json.loads(raw)
        if not isinstance(payload, dict):
            return
        root = args.codex_home / 'skill-analytics'
        keyfile, ledger = root / 'key', root / 'hooks.jsonl'
        if any(p.is_symlink() or p.is_junction() for p in (root, keyfile, ledger)):
            return
        key = bytes.fromhex(keyfile.read_text(encoding='ascii').strip())
        if len(key) != 32:
            return
        catalog = obs.skill_catalog(args.skills_root, args.project_skills_root, skip_unavailable_projects=True)
        rows = list(signals(payload, key, catalog))
        if not rows:
            return
        fd = os.open(ledger, os.O_APPEND | os.O_CREAT | os.O_WRONLY | getattr(os, 'O_BINARY', 0), 0o600)
        try:
            append_locked(fd, obs.jsonl(rows).encode('utf-8'))
        finally:
            os.close(fd)
    except (Exception, SystemExit):
        return


if __name__ == '__main__':
    main()
