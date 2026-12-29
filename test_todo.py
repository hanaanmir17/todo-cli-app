import contextlib
import io
import os
import tempfile
import unittest
from unittest import mock

import todo


class TodoTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.addCleanup(os.chdir, os.getcwd())
        os.chdir(folder.name)

    def run_cli(self, *args):
        output = io.StringIO()
        with mock.patch("sys.argv", ["todo.py", *args]), contextlib.redirect_stdout(output):
            todo.main()
        return output.getvalue()

    def add_two(self):
        self.run_cli("add", "first")
        self.run_cli("add", "second")

    def test_done_and_rm_use_the_listed_number(self):
        self.add_two()
        self.run_cli("done", "1")
        self.run_cli("rm", "2")
        self.assertEqual(todo.load_todos(), [{"text": "first", "done": True}])

    def test_numbers_outside_the_list_change_nothing(self):
        self.add_two()
        before = todo.load_todos()
        for command in ("done", "rm"):
            for number in ("0", "-1", "3"):
                with self.subTest(command=command, number=number):
                    self.assertIn("No task", self.run_cli(command, number))
                    self.assertEqual(todo.load_todos(), before)

    def test_text_instead_of_a_number_is_reported(self):
        self.add_two()
        self.assertIn("not a task number", self.run_cli("rm", "first"))
        self.assertEqual(len(todo.load_todos()), 2)


if __name__ == "__main__":
    unittest.main()
