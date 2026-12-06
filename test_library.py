# test_library.py
import json
import os
import tempfile
import unittest
from unittest import mock

import main
from library import LibraryManager
from media import Book, Magazine


class TestLibrarySystem(unittest.TestCase):
    def setUp(self):
        """Each test gets its own temporary data file, so the real library_data.json
        is never read, changed or deleted by the tests."""
        self.tmp = tempfile.TemporaryDirectory()
        self.data_file = os.path.join(self.tmp.name, "library_data.json")
        self.manager = LibraryManager(self.data_file)

    def tearDown(self):
        self.tmp.cleanup()

    def test_add_book(self):
        """Test Case 1: Verifies items add properly and modify tracking states."""
        book = Book(500, "Automated Testing", "Test Author", 340)
        self.assertTrue(self.manager.add_item(book))
        self.assertEqual(len(self.manager.inventory), 1)
        self.assertEqual(self.manager.stats, {"total_books": 1, "total_magazines": 0})

    def test_remove_item(self):
        """Test Case 2: Assures targeting explicit IDs drops items appropriately."""
        self.manager.add_item(Book(600, "Temporary Title", "Ghost Writer", 100))
        self.assertTrue(self.manager.remove_item(600))
        self.assertEqual(len(self.manager.inventory), 0)
        self.assertEqual(self.manager.stats["total_books"], 0)

    def test_remove_missing_item(self):
        self.assertFalse(self.manager.remove_item(12345))

    def test_search_by_title(self):
        """Test Case 3: Ensures lookups correctly parse through matching titles."""
        self.manager.add_item(Magazine(700, "Python Chronicles", "Tech Press", 12))
        results = self.manager.search_by_title("chronicles")  # case-insensitive
        self.assertEqual([m.title for m in results], ["Python Chronicles"])
        self.assertEqual(self.manager.search_by_title("Java"), [])

    def test_duplicate_id_rejected(self):
        self.assertTrue(self.manager.add_item(Book(1, "First", "A", 10)))
        self.assertFalse(self.manager.add_item(Magazine(1, "Second", "B", 2)))
        self.assertEqual(len(self.manager.inventory), 1)

    def test_sorted_inventory(self):
        for i in (3, 1, 2):
            self.manager.add_item(Book(i, f"Book {i}", "A", 10))
        self.assertEqual([x.item_id for x in self.manager.get_sorted_inventory()], [1, 2, 3])

    def test_data_persists_between_sessions(self):
        self.manager.add_item(Book(1, "Абай жолы", "Мухтар Ауэзов", 1200))  # non-ASCII text
        self.manager.add_item(Magazine(2, "Forbes Kazakhstan", "Forbes", 7))
        reloaded = LibraryManager(self.data_file)
        self.assertEqual([x.get_details() for x in reloaded.inventory],
                         [x.get_details() for x in self.manager.inventory])
        self.assertEqual(reloaded.stats, {"total_books": 1, "total_magazines": 1})

    def test_corrupt_file_is_kept_as_backup(self):
        with open(self.data_file, "w", encoding="utf-8") as f:
            f.write("{ not valid json")
        with mock.patch("builtins.print"):
            manager = LibraryManager(self.data_file)
        self.assertEqual(manager.inventory, [])
        self.assertTrue(os.path.exists(self.data_file + ".corrupt"))

    def test_missing_field_is_handled(self):
        with open(self.data_file, "w", encoding="utf-8") as f:
            json.dump([{"type": "Book", "item_id": 1, "title": "No pages"}], f)
        with mock.patch("builtins.print"):
            manager = LibraryManager(self.data_file)
        self.assertEqual(manager.inventory, [])

    def test_polymorphic_details(self):
        self.assertTrue(Book(1, "T", "A", 5).get_details().startswith("[Book]"))
        self.assertTrue(Magazine(2, "T", "P", 3).get_details().startswith("[Magazine]"))


class TestMenu(unittest.TestCase):
    """Drives the text menu with scripted input."""

    def run_menu(self, inputs, data_file):
        with mock.patch("builtins.input", side_effect=inputs), \
             mock.patch("builtins.print") as fake_print, \
             mock.patch("main.LibraryManager", lambda: LibraryManager(data_file)):
            main.main()
        return "\n".join(" ".join(map(str, c.args)) for c in fake_print.call_args_list)

    def test_add_view_and_exit(self):
        with tempfile.TemporaryDirectory() as tmp:
            data_file = os.path.join(tmp, "data.json")
            out = self.run_menu(
                ["1", "abc", "10", "", "Clean Code", "Robert Martin", "-5", "464",  # add book
                 "1", "10", "11", "Dup", "X", "1",                                   # duplicate ID 10 re-asked
                 "3", "6", "7"],
                data_file)
            self.assertIn("Invalid format", out)
            self.assertIn("cannot be empty", out)
            self.assertIn("Negative values", out)
            self.assertIn("ID 10 is already used", out)
            self.assertIn("[Book] ID: 10 | Title: Clean Code", out)
            self.assertIn("Grand Total Inventory Items: 2", out)


if __name__ == "__main__":
    unittest.main()
