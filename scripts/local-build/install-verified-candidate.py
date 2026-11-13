#!/usr/bin/env python3
"""Fail-closed one-pass local VoiceInk replacement; --dry-run never changes the installation."""
import argparse
import datetime
import hashlib
import json
import os
import pathlib
import plistlib
import shutil
import signal
import sqlite3
import subprocess
import tempfile
import time
import urllib.request
import uuid
import zipfile

ROOT = pathlib.Path('/Users/eme/.local/state/voiceink-adjusted-release/2026-11-13')
TARGET = pathlib.Path('/Applications/VoiceInk-GPL-2.27.app')
OLD_EXECUTABLE_SHA = 'd34cfac05590f1f0985d9497999af8b4ef271f850ca726a9ad1b0665f069d790'
CERT_SHA1 = '375709853770E19939779DFA288D2BF8CD6F473D'
APP_ID = 'com.prakashjoshipax.VoiceInk.GPL'
HELPER_ID = APP_ID + '.RefineXPC'
SUPPORT = pathlib.Path.home() / 'Library/Application Support' / APP_ID
PREFS = pathlib.Path.home() / 'Library/Preferences' / (APP_ID + '.plist')


def run(*args, capture=False, cwd=None, timeout=None):
    return subprocess.run(args, check=True, cwd=cwd, timeout=timeout, stdout=subprocess.PIPE if capture else subprocess.DEVNULL,
                          stderr=subprocess.PIPE if capture else subprocess.DEVNULL).stdout


def open_background(path):
    run('/usr/bin/open', '-g', str(path))


def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''): h.update(chunk)
    return h.hexdigest()


def info(app):
    with (app / 'Contents/Info.plist').open('rb') as f: return plistlib.load(f)


def executable(app):
    return app / 'Contents/MacOS' / info(app)['CFBundleExecutable']


def read_state(timeout=5):
    with (SUPPORT / 'Companion/connection.json').open() as f: descriptor = json.load(f)
    req = urllib.request.Request(descriptor['endpoint'] + '/v1/state', headers={'Authorization': 'Bearer ' + descriptor['token']})
    with urllib.request.urlopen(req, timeout=timeout) as response: state = json.load(response)
    return state['recordingState'], state['audioTranscription']['isProcessing']


def ensure_idle():
    recording, importing = read_state()
    if recording != 'idle' or importing: raise RuntimeError('Production is recording, processing, or importing audio')


def identity(app, expected_sha):
    if app.is_symlink(): raise RuntimeError('Candidate must not be a symlink')
    app = app.resolve(strict=True)
    if not app.is_relative_to(ROOT.resolve()): raise RuntimeError('Candidate outside private delivery root')
    if sha(executable(app)) != expected_sha: raise RuntimeError('Candidate executable differs from accepted hash')
    helper = app / 'Contents/XPCServices/VoiceInkRefineXPC.xpc'
    for bundle, ident, requirement in [(app, APP_ID, 'app-designated-requirement.txt'), (helper, HELPER_ID, 'helper-designated-requirement.txt')]:
        data = info(bundle)
        if (data.get('CFBundleIdentifier'), data.get('CFBundleShortVersionString'), data.get('CFBundleVersion')) != (ident, '2.27', '227.1'):
            raise RuntimeError('Candidate metadata does not match accepted build')
        req = (ROOT / 'preflight' / requirement).read_text().strip()
        run('/usr/bin/codesign', '--verify', '--strict', '-R', '=' + req, str(bundle))
    run('/usr/bin/codesign', '--verify', '--deep', '--strict', str(app))
    appinfo = info(app)
    if any(key in appinfo for key in ('SUFeedURL', 'SUPublicEDKey')) or appinfo.get('SUEnableAutomaticChecks') is not False or appinfo.get('SUEnableInstallerLauncherService') is not False:
        raise RuntimeError('Candidate updater metadata is not disabled')
    with tempfile.TemporaryDirectory(prefix='voiceink-cert-check-') as td:
        run('/usr/bin/codesign', '-d', '--extract-certificates', str(app), cwd=td)
        cert = pathlib.Path(td) / 'codesign0'
        actual = run('/usr/bin/openssl', 'x509', '-inform', 'DER', '-in', str(cert), '-noout', '-fingerprint', '-sha1', capture=True).decode().split('=', 1)[1].strip().replace(':', '').upper()
        if actual != CERT_SHA1: raise RuntimeError('Candidate signing certificate does not match the existing installation')
    expected_entitlements = json.loads((ROOT / 'preflight/entitlements.json').read_text())
    for bundle, key in [(app, 'app'), (helper, 'helper')]:
        raw = run('/usr/bin/codesign', '-d', '--entitlements', ':-', str(bundle), capture=True)
        if plistlib.loads(raw) != expected_entitlements[key]: raise RuntimeError('Entitlements do not match preflight')
    return app


def processes():
    rows = run('/bin/ps', '-axo', 'pid=,command=', capture=True, timeout=2).decode().splitlines()
    app_exec = str(TARGET / 'Contents/MacOS/VoiceInk')
    helper_exec = str(TARGET / 'Contents/XPCServices/VoiceInkRefineXPC.xpc/Contents/MacOS/VoiceInkRefineXPC')
    matches = []
    for row in rows:
        parts = row.strip().split(None, 1)
        if len(parts) == 2 and parts[1] in (app_exec, helper_exec):
            pid = int(parts[0]); start = run('/bin/ps', '-p', str(pid), '-o', 'lstart=', capture=True, timeout=2).decode().strip()
            matches.append((pid, start, parts[1]))
    return matches


def same_process(item):
    pid, started, command = item
    try:
        actual_start = run('/bin/ps', '-p', str(pid), '-o', 'lstart=', capture=True, timeout=2).decode().strip()
        actual_command = run('/bin/ps', '-p', str(pid), '-o', 'command=', capture=True, timeout=2).decode().strip()
    except subprocess.CalledProcessError: return False
    return actual_start == started and actual_command == command


def drain_old_helpers(processes_fn=processes, same_fn=same_process, stop_fn=os.kill,
                      now=time.monotonic, sleep=time.sleep, timeout=10):
    """Find newly spawned helpers after app shutdown; require two stable empty reads."""
    helper_exec = str(TARGET / 'Contents/XPCServices/VoiceInkRefineXPC.xpc/Contents/MacOS/VoiceInkRefineXPC')
    deadline = now() + timeout
    empty_reads = 0
    signaled = set()
    while now() < deadline:
        helpers = [item for item in processes_fn() if item[2] == helper_exec]
        if not helpers:
            empty_reads += 1
            if empty_reads == 2: return
        else:
            empty_reads = 0
            for item in helpers:
                if item not in signaled and same_fn(item):
                    try:
                        stop_fn(item[0], signal.SIGTERM)
                    except ProcessLookupError:
                        pass  # It exited after the identity check.
                    signaled.add(item)
        remaining = deadline - now()
        if remaining > 0: sleep(min(.1, remaining))
    raise RuntimeError('Previous helpers did not stop within the deadline')


def wait_for_new_endpoint(observed, processes_fn=processes, same_fn=same_process, state_fn=read_state,
                          now=time.monotonic, sleep=time.sleep, timeout=60):
    """Bound all retries globally and reread the descriptor on every state request."""
    deadline = now() + timeout
    app_exec = str(TARGET / 'Contents/MacOS/VoiceInk')
    while True:
        remaining = deadline - now()
        if remaining <= 0: raise RuntimeError('New process or its fresh Companion endpoint did not become ready')
        candidates = [p for p in processes_fn() if p[2] == app_exec and p not in observed]
        if len(candidates) == 1 and same_fn(candidates[0]):
            remaining = deadline - now()
            if remaining <= 0: continue
            try:
                state_fn(timeout=min(2, remaining))
                return candidates[0]
            except (OSError, ValueError, KeyError): pass
        remaining = deadline - now()
        if remaining > 0: sleep(min(.1, remaining))


def snapshot_sqlite(source, dest):
    with sqlite3.connect(source.resolve().as_uri() + '?mode=ro', uri=True) as src, sqlite3.connect(dest) as target:
        src.backup(target)
        if target.execute('PRAGMA integrity_check').fetchone()[0] != 'ok': raise RuntimeError('SQLite backup integrity check failed')


def backup(destination):
    destination.mkdir(parents=True, exist_ok=False)
    for name in ('default.store', 'dictionary.store', 'stats.store'):
        snapshot_sqlite(SUPPORT / name, destination / name)
    before = PREFS.stat(); shutil.copy2(PREFS, destination / 'preferences.plist'); after = PREFS.stat()
    if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns): raise RuntimeError('Preferences changed during backup')
    archive = destination / 'previous-app.zip'
    run('/usr/bin/ditto', '-c', '-k', '--sequesterRsrc', '--keepParent', str(TARGET), str(archive))
    with zipfile.ZipFile(archive) as z:
        if z.testzip() is not None: raise RuntimeError('Application backup CRC failed')
    return {p.name: sha(p) for p in destination.iterdir() if p.is_file()}


def swap(stage, target, previous):
    os.rename(target, previous)
    try: os.rename(stage, target)
    except BaseException:
        os.rename(previous, target)
        raise


def apply(candidate, expected_sha):
    ensure_idle()
    observed = processes()
    apps = [p for p in observed if p[2] == str(TARGET / 'Contents/MacOS/VoiceInk')]
    if len(apps) > 1: raise RuntimeError('More than one production app process is running')
    backupdir = ROOT / 'backups' / ('install-' + datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ') + '-' + uuid.uuid4().hex[:8])
    receipt = {'before': backup(backupdir), 'candidate_executable_sha256': expected_sha}
    nonce = uuid.uuid4().hex
    stage = TARGET.parent / ('.voiceink-stage-' + nonce)
    previous = TARGET.parent / ('.voiceink-previous-' + nonce)
    if stage.exists() or previous.exists(): raise RuntimeError('Staging destination already exists')
    run('/usr/bin/ditto', str(candidate), str(stage))
    old_stopped = False
    swapped = False
    try:
        # A staging copy is still signed; never launch it or resolve it by bundle identifier.
        run('/usr/bin/codesign', '--verify', '--deep', '--strict', str(stage))
        if sha(executable(stage)) != expected_sha: raise RuntimeError('Staged executable hash mismatch')
        ensure_idle()
        if sha(executable(TARGET)) != OLD_EXECUTABLE_SHA: raise RuntimeError('Production bundle changed during preflight')
        for item in apps:
            if not same_process(item):
                if not any(p[2] == item[2] for p in processes()): continue
                raise RuntimeError('Production process identity changed')
            try:
                os.kill(item[0], signal.SIGTERM)
            except ProcessLookupError:
                continue  # It exited naturally after the identity check.
            old_stopped = True
            for _ in range(100):
                if not same_process(item): break
                time.sleep(.1)
            else: raise RuntimeError('Production process did not stop')
        # The helper can be launched independently after the earlier snapshot.
        drain_old_helpers()
        # Capture any writes between the initial live snapshot and application shutdown.
        post = backupdir / 'after-stop'; post.mkdir()
        for name in ('default.store', 'dictionary.store', 'stats.store'): snapshot_sqlite(SUPPORT / name, post / name)
        shutil.copy2(PREFS, post / 'preferences.plist')
        swap(stage, TARGET, previous)
        swapped = True
        receipt.update(status='swapped_pending_verification', rollback_bundle=str(previous), installed_executable_sha256=sha(executable(TARGET)))
        (backupdir / 'receipt.json').write_text(json.dumps(receipt, indent=2))
        try:
            run('/usr/bin/codesign', '--verify', '--deep', '--strict', str(TARGET))
            lsregister = '/System/Library/Frameworks/CoreServices.framework/Frameworks/LaunchServices.framework/Support/lsregister'
            run(lsregister, '-f', str(TARGET))
            open_background(TARGET)
            wait_for_new_endpoint(observed)
        except BaseException:
            current = [p for p in processes() if p[2] == str(TARGET / 'Contents/MacOS/VoiceInk') and p not in observed]
            if len(current) > 1: raise RuntimeError('Ambiguous new processes; manual rollback required')
            if current:
                try:
                    new_state, importing = read_state()
                except (OSError, ValueError, KeyError) as error:
                    raise RuntimeError('Cannot establish whether new app is idle; leave it running and review the receipt') from error
                if new_state != 'idle' or importing:
                    raise RuntimeError('New app is active; leave it running and review the receipt')
            for item in current:
                if not same_process(item): raise RuntimeError('New process identity changed; manual rollback required')
                os.kill(item[0], signal.SIGTERM)
                for _ in range(100):
                    if not same_process(item): break
                    time.sleep(.1)
                else: raise RuntimeError('New process did not stop; manual rollback required')
            for item in processes():
                if item[2] == str(TARGET / 'Contents/XPCServices/VoiceInkRefineXPC.xpc/Contents/MacOS/VoiceInkRefineXPC') and same_process(item):
                    os.kill(item[0], signal.SIGTERM)
                    for _ in range(100):
                        if not same_process(item): break
                        time.sleep(.1)
                    else: raise RuntimeError('New helper did not stop; manual rollback required')
            failed = TARGET.parent / ('.voiceink-failed-' + nonce)
            os.rename(TARGET, failed); os.rename(previous, TARGET)
            lsregister = '/System/Library/Frameworks/CoreServices.framework/Frameworks/LaunchServices.framework/Support/lsregister'
            run(lsregister, '-f', str(TARGET))
            open_background(TARGET)
            raise
        receipt.update(status='swapped', rollback_bundle=str(previous), installed_executable_sha256=sha(executable(TARGET)))
        (backupdir / 'receipt.json').write_text(json.dumps(receipt, indent=2))
        return receipt
    except BaseException:
        if old_stopped and not swapped and TARGET.exists() and not any(p[2] == str(TARGET / 'Contents/MacOS/VoiceInk') for p in processes()):
            open_background(TARGET)
        raise
    finally:
        if stage.exists(): shutil.rmtree(stage)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--candidate', type=pathlib.Path, required=True)
    parser.add_argument('--expected-sha256', required=True)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument('--dry-run', action='store_true'); modes.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    if len(args.expected_sha256) != 64 or any(c not in '0123456789abcdef' for c in args.expected_sha256): raise RuntimeError('Expected SHA-256 must be lowercase hexadecimal')
    if TARGET.is_symlink() or sha(executable(TARGET)) != OLD_EXECUTABLE_SHA or info(TARGET).get('CFBundleIdentifier') != APP_ID:
        raise RuntimeError('Current production bundle no longer matches the verified baseline')
    candidate = identity(args.candidate, args.expected_sha256)
    if args.dry_run:
        recording, importing = read_state()
        idle = recording == 'idle' and not importing
        print(json.dumps({'status': 'dry_run_verified' if idle else 'dry_run_verified_production_busy', 'production_idle': idle, 'candidate_executable_sha256': args.expected_sha256, 'production_processes': len(processes())}))
    else:
        ensure_idle()
        print(json.dumps(apply(candidate, args.expected_sha256)))


if __name__ == '__main__': main()
