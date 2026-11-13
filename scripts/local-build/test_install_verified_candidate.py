#!/usr/bin/env python3
"""Fixture-only checks: no reads or writes to the production application or its stores."""
import importlib.util
import pathlib
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

path = pathlib.Path(__file__).with_name('install-verified-candidate.py')
spec = importlib.util.spec_from_file_location('voiceink_installer', path)
installer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(installer)

class InstallerFixtureTests(unittest.TestCase):
    def test_swap_and_recovery_when_second_rename_fails(self):
        with tempfile.TemporaryDirectory() as root:
            root = pathlib.Path(root)
            old = root / 'installed'; old.mkdir(); (old / 'value').write_text('old')
            stage = root / 'missing'; backup = root / 'old'
            with self.assertRaises(FileNotFoundError): installer.swap(stage, old, backup)
            self.assertEqual((old / 'value').read_text(), 'old')
            self.assertFalse(backup.exists())
            stage.mkdir(); (stage / 'value').write_text('new')
            installer.swap(stage, old, backup)
            self.assertEqual((old / 'value').read_text(), 'new')
            self.assertEqual((backup / 'value').read_text(), 'old')

    def test_launch_keeps_current_focus(self):
        with patch.object(installer, 'run') as run:
            installer.open_background(pathlib.Path('/fixture/VoiceInk.app'))
            run.assert_called_once_with('/usr/bin/open', '-g', '/fixture/VoiceInk.app')

    def test_helper_spawned_after_backup_is_drained(self):
        helper = (42, 'new start', str(installer.TARGET / 'Contents/XPCServices/VoiceInkRefineXPC.xpc/Contents/MacOS/VoiceInkRefineXPC'))
        snapshots = iter([[helper], [helper], [], []])
        stops = []
        clock = [0.0]
        installer.drain_old_helpers(processes_fn=lambda: next(snapshots), same_fn=lambda item: True,
            stop_fn=lambda pid, sig: stops.append(pid), now=lambda: clock[0],
            sleep=lambda duration: clock.__setitem__(0, clock[0] + duration), timeout=5)
        self.assertEqual(stops, [42])

    def test_helper_exiting_during_signal_is_success(self):
        helper = (42, 'start', str(installer.TARGET / 'Contents/XPCServices/VoiceInkRefineXPC.xpc/Contents/MacOS/VoiceInkRefineXPC'))
        snapshots = iter([[helper], [], []]); clock = [0.0]
        def gone(pid, sig): raise ProcessLookupError()
        installer.drain_old_helpers(processes_fn=lambda: next(snapshots), same_fn=lambda item: True,
            stop_fn=gone, now=lambda: clock[0], sleep=lambda duration: clock.__setitem__(0, clock[0] + duration), timeout=5)

    def test_endpoint_timeouts_respect_global_deadline(self):
        app = (123, 'new start', str(installer.TARGET / 'Contents/MacOS/VoiceInk'))
        clock = [0.0]; waits = []
        def timed_out(timeout):
            waits.append(timeout); clock[0] += timeout
            raise TimeoutError('fixture')
        with self.assertRaisesRegex(RuntimeError, 'did not become ready'):
            installer.wait_for_new_endpoint([], processes_fn=lambda: [app], same_fn=lambda item: True,
                state_fn=timed_out, now=lambda: clock[0],
                sleep=lambda duration: clock.__setitem__(0, clock[0] + duration), timeout=6)
        self.assertLessEqual(clock[0], 6)
        self.assertTrue(all(0 < wait <= 2 for wait in waits))

    def test_sqlite_online_backup_integrity(self):
        with tempfile.TemporaryDirectory() as root:
            root = pathlib.Path(root); source = root / 'source.sqlite'; dest = root / 'copy.sqlite'
            with sqlite3.connect(source) as db:
                db.execute('PRAGMA journal_mode=WAL'); db.execute('CREATE TABLE sample(value TEXT)')
                db.execute('INSERT INTO sample VALUES (?)', ('fixture',)); db.commit()
                installer.snapshot_sqlite(source, dest)
            with sqlite3.connect(dest) as copy:
                self.assertEqual(copy.execute('SELECT value FROM sample').fetchone(), ('fixture',))
                self.assertEqual(copy.execute('PRAGMA integrity_check').fetchone(), ('ok',))

if __name__ == '__main__': unittest.main()
