# library.py
import json
import os
import tempfile

from media import Book, Magazine, item_from_dict

DEFAULT_DATA_FILE = "library_data.json"


class LibraryManager:
    def __init__(self, data_file=DEFAULT_DATA_FILE):
        # Collections: List to hold objects; statistics are computed from it (see `stats`)
        self.data_file = data_file
        self.inventory = []
        self.load_data()

    @property
    def stats(self):
        """Dictionary of counts, always computed from the inventory so it can never drift."""
        return {
            "total_books": sum(isinstance(item, Book) for item in self.inventory),
            "total_magazines": sum(isinstance(item, Magazine) for item in self.inventory),
        }

    def find_by_id(self, item_id):
        return next((item for item in self.inventory if item.item_id == item_id), None)

    def add_item(self, item):
        """Custom Function 1: Adds an item if its ID is not taken yet. Returns True on success."""
        if self.find_by_id(item.item_id) is not None:
            return False  # IDs must be unique, otherwise delete/search become ambiguous
        self.inventory.append(item)
        self.save_data()
        return True

    def remove_item(self, item_id):
        """Custom Function 2: Removes the item matching the ID. Returns True if it existed."""
        item = self.find_by_id(item_id)
        if item is None:
            return False
        self.inventory.remove(item)
        self.save_data()
        return True

    def search_by_title(self, search_title):
        """Custom Function 3: Advanced concept using lambda and filter()."""
        # Filters inventory matching search string case-insensitively
        needle = search_title.strip().lower()
        return list(filter(lambda x: needle in x.title.lower(), self.inventory))

    def get_sorted_inventory(self):
        """Custom Function 4: Sorts inventory explicitly using sorted()."""
        return sorted(self.inventory, key=lambda x: x.item_id)

    def save_data(self):
        """Saves the inventory to the JSON data file.

        Writes to a temporary file first and then replaces the old file, so a crash in the
        middle of saving can never leave a half-written (corrupted) data file.
        """
        data_to_save = [item.to_dict() for item in self.inventory]
        directory = os.path.dirname(os.path.abspath(self.data_file))
        fd, tmp_path = tempfile.mkstemp(dir=directory, suffix=".tmp")
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                json.dump(data_to_save, f, indent=4, ensure_ascii=False)
            os.replace(tmp_path, self.data_file)
        except BaseException:
            os.remove(tmp_path)
            raise

    def load_data(self):
        """Loads data from the JSON file using Try-Except error blocks.

        A damaged file is NOT overwritten silently: it is renamed to *.corrupt so the data
        can still be recovered, and the program starts with an empty catalogue.
        """
        if not os.path.exists(self.data_file):
            return 0  # Default structural fallback return

        try:
            with open(self.data_file, "r", encoding="utf-8") as f:
                data = json.load(f)
            self.inventory = [item_from_dict(entry) for entry in data]
        except (json.JSONDecodeError, KeyError, TypeError, ValueError, OSError):
            backup = self.data_file + ".corrupt"
            os.replace(self.data_file, backup)
            print(f"Notice: could not read {self.data_file}; it was moved to {backup}. "
                  "Starting with an empty catalogue.")
            self.inventory = []
            return 0
        return len(self.inventory)
