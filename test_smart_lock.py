import io
import secrets
import unittest
from unittest.mock import patch

import smart_lock


class SmartLockTests(unittest.TestCase):
    def setUp(self):
        self.key = secrets.token_hex(8)
        self.door = smart_lock.SmartLock(self.key)

    def test_initial_state(self):
        self.assertEqual(self.door.get_status(), "LOCKED")

    def test_reject_blank(self):
        with self.assertRaises(ValueError):
            smart_lock.SmartLock("  ")

    def test_wrong_password(self):
        self.assertFalse(self.door.unlock(self.key + "!"))
        self.assertTrue(self.door.is_locked)

    def test_unlock_and_relock(self):
        self.assertTrue(self.door.unlock(self.key))
        self.assertEqual(self.door.get_status(), "UNLOCKED")
        self.door.lock()
        self.door.lock()
        self.assertTrue(self.door.is_locked)

    def test_dialog(self):
        commands = ["status", "unlock", "unlock", "Is my door locked?", "lock", "exit"]
        with patch("builtins.input", side_effect=commands), \
             patch("smart_lock.getpass", side_effect=["", self.key, self.key + "!", self.key]), \
             patch("sys.stdout", new_callable=io.StringIO) as output:
            smart_lock.run_chatbot()
        transcript = output.getvalue()
        self.assertIn("Incorrect password", transcript)
        self.assertEqual(transcript.count("Door is UNLOCKED."), 2)
        self.assertNotIn(self.key, transcript)
        self.assertTrue(transcript.endswith("Goodbye!\n"))
