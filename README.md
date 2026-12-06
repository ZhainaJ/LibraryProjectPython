# Library Management System (Python OOP)

A command-line catalogue for books and magazines that demonstrates core Python OOP:

- **Inheritance:** `Book` and `Magazine` extend `Media`.
- **Polymorphism:** each type overrides `get_details()` and `to_dict()`.
- **Collections:** a list holds the inventory; statistics are a dictionary computed from it.
- **Functional tools:** `filter()` with a `lambda` for search, `sorted()` for the catalogue view.
- **Persistence:** JSON file, written atomically; a damaged file is kept as `*.corrupt`, not overwritten.
- **Error handling:** validated numeric and text input; duplicate IDs are rejected.

## Run
```bash
python main.py
```
Data is stored in `library_data.json` in the current folder.

## Tests
```bash
python -m unittest -v
```
The tests use temporary files and never touch your real `library_data.json`.

## Files
| File | Purpose |
|---|---|
| `media.py` | `Media`, `Book`, `Magazine` classes and JSON (de)serialisation |
| `library.py` | `LibraryManager`: add, remove, search, sort, save, load |
| `main.py` | Text menu |
| `test_library.py` | 11 unit tests (manager, persistence, corrupted data, menu) |
