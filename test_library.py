# test_library.py
import unittest
import os
from media import Book, Magazine
from library import LibraryManager

class TestLibrarySystem(unittest.TestCase):
    def setUp(self):
        """Pre-test configuration setup."""
        self.manager = LibraryManager()
        # Enforce an empty working cache for tests
        self.manager.inventory = []
        self.manager.stats = {"total_books": 0, "total_magazines": 0}

    def test_add_book(self):
        """Test Case 1: Verifies items add properly and modify tracking states."""
        book = Book(500, "Automated Testing", "Test Author", 340)
        action = self.manager.add_item(book)
        self.assertTrue(action)
        self.assertEqual(len(self.manager.inventory), 1)
        self.assertEqual(self.manager.stats["total_books"], 1)

    def test_remove_item(self):
        """Test Case 2: Assures targeting explicit IDs drops items appropriately."""
        book = Book(600, "Temporary Title", "Ghost Writer", 100)
        self.manager.add_item(book)
        removal_action = self.manager.remove_item(600)
        self.assertTrue(removal_action)
        self.assertEqual(len(self.manager.inventory), 0)

    def test_search_by_title(self):
        """Test Case 3: Ensures lookups correctly parse through matching titles."""
        magazine = Magazine(700, "Python Chronicles", "Tech Press", 12)
        self.manager.add_item(magazine)
        query_lookup = self.manager.search_by_title("Chronicles")
        self.assertEqual(len(query_lookup), 1)
        self.assertEqual(query_lookup[0].title, "Python Chronicles")

    def tearDown(self):
        """Post-test environmental cleanups."""
        if os.path.exists("library_data.json"):
            try:
                os.remove("library_data.json")
            except OSError:
                pass

if __name__ == "__main__":
    unittest.main()