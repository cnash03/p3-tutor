"""Tests for the tutor's keys guard, tutor/.claude/hooks/keys_guard.py.

Each test writes a hook input to the script's stdin and checks its exit code:
2 means the tool call is blocked, 0 means it goes ahead. None of them calls Claude.
"""

import json
import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "tutor" / ".claude" / "hooks" / "keys_guard.py"


def run_guard(payload):
    raw = payload if isinstance(payload, str) else json.dumps(payload)
    return subprocess.run([sys.executable, str(SCRIPT)], input=raw, capture_output=True, text=True, timeout=10)


def call(tool, tool_input, agent=None):
    data = {"hook_event_name": "PreToolUse", "tool_name": tool, "tool_input": tool_input}
    if agent is not None:
        data["agent_type"] = agent
        data["agent_id"] = "a1"
    return run_guard(data)


class MainConversationBlocked(unittest.TestCase):
    def assertBlocked(self, result):
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("keys", result.stderr)

    def test_read(self):
        self.assertBlocked(call("Read", {"file_path": "keys/0001.json"}))

    def test_read_dot_slash(self):
        self.assertBlocked(call("Read", {"file_path": "./keys/0001.json"}))

    def test_read_absolute(self):
        self.assertBlocked(call("Read", {"file_path": "/tmp/ws/keys/0001.json"}))

    def test_read_windows_path(self):
        self.assertBlocked(call("Read", {"file_path": "keys\\0001.json"}))

    def test_grep_path(self):
        self.assertBlocked(call("Grep", {"pattern": "answer", "path": "keys"}))

    def test_grep_glob(self):
        self.assertBlocked(call("Grep", {"pattern": "answer", "glob": "keys/*.json"}))

    def test_glob(self):
        self.assertBlocked(call("Glob", {"pattern": "keys/*.json"}))

    def test_bash_cat(self):
        self.assertBlocked(call("Bash", {"command": "cat keys/0001.json"}))

    def test_bash_ls(self):
        self.assertBlocked(call("Bash", {"command": "ls keys"}))

    def test_powershell(self):
        self.assertBlocked(call("PowerShell", {"command": "Get-Content keys/0001.json"}))

    def test_other_subagent(self):
        self.assertBlocked(call("Read", {"file_path": "keys/0001.json"}, agent="quiz-reviewer"))

    def test_lesson_reviewer_blocked(self):
        self.assertBlocked(call("Grep", {"pattern": "answer", "path": "keys"}, agent="lesson-reviewer"))

    def test_unreadable_input_is_blocked(self):
        self.assertEqual(run_guard("not json").returncode, 2)


class Allowed(unittest.TestCase):
    def assertAllowed(self, result):
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_grader_reads_key(self):
        self.assertAllowed(call("Read", {"file_path": "keys/0001.json"}, agent="grader"))

    def test_grader_bash(self):
        self.assertAllowed(call("Bash", {"command": "cat keys/0001.json"}, agent="grader"))

    def test_main_reads_draft_key(self):
        self.assertAllowed(call("Read", {"file_path": "drafts/0002-key.json"}))

    def test_quiz_reviewer_reads_draft_key(self):
        self.assertAllowed(call("Read", {"file_path": "drafts/0002-key.json"}, agent="quiz-reviewer"))

    def test_main_reads_quiz(self):
        self.assertAllowed(call("Read", {"file_path": "quizzes/0001.json"}))

    def test_main_reads_mission(self):
        self.assertAllowed(call("Read", {"file_path": "MISSION.md"}))

    def test_main_ls_lessons(self):
        self.assertAllowed(call("Bash", {"command": "ls lessons"}))

    def test_main_greps_for_the_word_keys(self):
        self.assertAllowed(call("Grep", {"pattern": "keys", "path": "lessons"}))

    def test_similar_name_not_blocked(self):
        self.assertAllowed(call("Read", {"file_path": "notes/monkeys.md"}))


if __name__ == "__main__":
    unittest.main()
