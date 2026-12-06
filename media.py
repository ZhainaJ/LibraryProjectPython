# media.py


class Media:
    """Base Class representing a generic media item."""

    def __init__(self, item_id, title, author):
        self.item_id = item_id  # Unique numeric ID
        self.title = title
        self.author = author

    def get_details(self):
        """Polymorphic method to be overridden by subclasses."""
        return f"ID: {self.item_id} | Title: {self.title} | Author: {self.author}"

    def to_dict(self):
        """Serialises the item for the JSON data file (each subclass adds its own field)."""
        return {"type": type(self).__name__, "item_id": self.item_id,
                "title": self.title, "author": self.author}


class Book(Media):
    """Subclass inheriting from Media (Inheritance)."""

    def __init__(self, item_id, title, author, pages):
        # Call the parent constructor
        super().__init__(item_id, title, author)
        self.pages = pages

    def get_details(self):
        """Overriding parent method (Polymorphic Behavior)."""
        return f"[Book] ID: {self.item_id} | Title: {self.title} | Author: {self.author} | Pages: {self.pages}"

    def to_dict(self):
        return {**super().to_dict(), "pages": self.pages}


class Magazine(Media):
    """Subclass inheriting from Media (Inheritance)."""

    def __init__(self, item_id, title, author, issue):
        super().__init__(item_id, title, author)
        self.issue = issue

    def get_details(self):
        """Overriding parent method (Polymorphic Behavior)."""
        return f"[Magazine] ID: {self.item_id} | Title: {self.title} | Author: {self.author} | Issue #: {self.issue}"

    def to_dict(self):
        return {**super().to_dict(), "issue": self.issue}


def item_from_dict(data):
    """Rebuilds a Book or Magazine from its saved dictionary."""
    if data["type"] == "Book":
        return Book(data["item_id"], data["title"], data["author"], data["pages"])
    if data["type"] == "Magazine":
        return Magazine(data["item_id"], data["title"], data["author"], data["issue"])
    raise ValueError(f"Unknown item type: {data['type']!r}")
